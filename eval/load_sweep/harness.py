"""Offered-load sweep under candidate-tree faults (protocol.json); run or verify offline."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
from statistics import fmean
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
from eval.baselines_v8.export_v8_baselines import paired_contrast  # noqa: E402
from eval.baselines_v8.harness_v8_baselines import SEEDS, TRACES, TRACE_FILES, _load_repo  # noqa: E402
from eval.tree_faults.engine import STRATEGIES, run_tree  # noqa: E402
from eval.tree_faults.harness import CONDITIONS as TREE_CONDITIONS  # noqa: E402

SPEC = json.loads((HERE / "protocol.json").read_text())
RUN = ROOT / "runs/v10_load_sweep"
QUEUE30 = ROOT / "runs/queue30/summary.json"
LOADS = tuple(SPEC["loads"])
PROFILES = tuple(SPEC["duration_profiles"])
BASE = TREE_CONDITIONS["nominal"]
METRICS = ("merged_prs", "false_rejection_rate", "p50_latency_min", "p95_latency_min",
           "throughput_prs_per_hr", "makespan_hr", "drain_hr", "runner_utilization",
           "ci_minutes_per_merged_pr", "stale_rechecks", "canceled_ci_minutes",
           "mean_root_batch_size", "rejected_defective", "rejected_persistent_conflict",
           "rejected_false_flaky")
CONTRASTS = [
    ("SSMQ-FilteredCone", "FIFOBatchRetry"),
    ("SSMQ-FilteredCone", "FilteredCone-NoOverlapPromotion"),
    ("SSMQ-FilteredCone", "SSMQ-NoCone"),
    ("StackedBatch-FilteredCone", "StackedBatch-FIFO"),
    ("StackedSingle-FilteredCone", "StackedSingle-FIFO"),
]
CONTRAST_METRICS = ("merged_prs", "false_rejection_rate", "p95_latency_min",
                    "throughput_prs_per_hr", "makespan_hr", "ci_minutes_per_merged_pr")


def durations():
    """Duration profiles; observed moments are read from the sealed 30-day audit."""
    queue = json.loads(QUEUE30.read_text())
    out = {"synthetic": (BASE.ci_duration_min, BASE.ci_duration_std)}
    for name, repo in (("typescript_observed", "microsoft/TypeScript"),
                       ("cargo_observed", "rust-lang/cargo")):
        stats = queue[repo]["by_workflow"]["CI"]["elapsed_min_success"]
        out[name] = (stats["mean"], stats["std"])
    return out


def trace_rates():
    """Observed merge rate (PRs/hr) of each evaluation suffix, from merge timestamps."""
    rates = {}
    for repo, path in zip(TRACES, TRACE_FILES):
        rows = json.loads(path.read_text())
        times = sorted(datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")) for r in rows)
        suffix = times[int(len(times) * BASE.warmup_fraction):]
        span = (suffix[-1] - suffix[0]).total_seconds() / 3600
        rates[repo] = (len(suffix) - 1) / span
    return rates


def multiplier(load, repo):
    if load == "trace":
        return trace_rates()[repo] / SPEC["baseline_arrivals_per_hr"]
    return float(SPEC["loads"][load])


def cell(spec):
    profile, load, repo, seed = spec
    g, fg, records = _load_repo(repo)
    mean, std = durations()[profile]
    velocity = multiplier(load, repo)
    cfg = replace(BASE, velocity_multiplier=velocity, ci_duration_min=mean, ci_duration_std=std)
    span_hr = max(r.arrival_min for r in records) / velocity / 60
    rows = []
    for strategy in STRATEGIES:
        m = run_tree(g, fg, records, strategy, cfg, seed)
        if not m.merged_prs:
            raise ValueError("Empty survivor set")
        row = dict(profile=profile, load=load, repo=repo, seed=seed, strategy=strategy,
                   offered_prs_per_hr=velocity * SPEC["baseline_arrivals_per_hr"],
                   arrival_span_hr=span_hr, makespan_hr=m.sim_duration_hr,
                   drain_hr=m.sim_duration_hr - span_hr)
        for name in ("merged_prs", "rejected_prs", "clean_prs_total", "escaped_defects",
                     "false_rejection_rate", "p50_latency_min", "p95_latency_min",
                     "throughput_prs_per_hr", "runner_utilization", "ci_minutes_per_merged_pr",
                     "stale_rechecks", "canceled_ci_minutes", "mean_root_batch_size",
                     "rejected_defective", "rejected_persistent_conflict", "rejected_false_flaky",
                     "total_ci_runs", "wasted_ci_runs"):
            row[name] = getattr(m, name)
        rows.append(row)
    return rows


def summarize(rows):
    out = {"trace_rates_prs_per_hr": trace_rates(),
           "duration_profiles": {k: list(v) for k, v in durations().items()}}
    for profile in PROFILES:
        out[profile] = {}
        for load in LOADS:
            sample = [r for r in rows if r["profile"] == profile and r["load"] == load]
            block = {"offered_prs_per_hr": {repo: next(r["offered_prs_per_hr"] for r in sample
                                                        if r["repo"] == repo) for repo in TRACES},
                     "means": {}, "by_repo_means": {}, "contrasts": {}}
            for s in STRATEGIES:
                srows = [r for r in sample if r["strategy"] == s]
                block["means"][s] = {m: fmean(r[m] for r in srows) for m in METRICS}
                block["by_repo_means"][s] = {
                    repo: {m: fmean(r[m] for r in srows if r["repo"] == repo)
                           for m in ("merged_prs", "p95_latency_min", "throughput_prs_per_hr",
                                     "makespan_hr")} for repo in TRACES}
            for left, right in CONTRASTS:
                block["contrasts"][f"{left} minus {right}"] = {
                    m: paired_contrast(sample, left, right, m) for m in CONTRAST_METRICS}
            out[profile][load] = block
    return out


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def input_paths():
    return [*TRACE_FILES, QUEUE30, HERE / "protocol.json", HERE / "__init__.py", Path(__file__).resolve(),
            *sorted((ROOT / "src/ssmq").glob("*.py")), *sorted((ROOT / "eval/tree_faults").glob("*.py")),
            *(ROOT / "eval/baselines_v8" / n for n in ("__init__.py", "engine.py", "export_v8_baselines.py",
                                                     "harness_v8_baselines.py", "specs.py"))]


def consistency(rows):
    """Synthetic x5/x15 cells must equal the sealed candidate-tree nominal/saturated cells."""
    sealed = {(r["condition"], r["repo"], r["seed"], r["strategy"]): r
              for r in json.loads((ROOT / "runs/v10_tree_controlled/metrics.json").read_text())}
    checked = 0
    for r in rows:
        cond = {"x5": "nominal", "x15": "saturated"}.get(r["load"])
        if r["profile"] != "synthetic" or cond is None:
            continue
        ref = sealed[(cond, r["repo"], r["seed"], r["strategy"])]
        if ref["merged_prs"] != r["merged_prs"] or ref["p95_latency_min"] != r["p95_latency_min"]:
            raise ValueError(f"Load sweep disagrees with sealed tree run at {cond}/{r['repo']}/{r['seed']}/{r['strategy']}")
        checked += 1
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.verify_only:
        manifest = json.loads((RUN / "manifest.json").read_text())
        required = ("run_id", "timestamp_utc", "git_commit", "harness_sha256",
                    "dataset_sha256", "command", "seeds", "artifact_sha256")
        if [k for k in required if not manifest.get(k)]:
            raise ValueError("Incomplete manifest")
        for name, hashed in manifest["inputs"].items():
            if digest(ROOT / name) != hashed:
                raise ValueError(name)
        if manifest["artifact_sha256"] != digest(RUN / "metrics.json"):
            raise ValueError("metrics hash")
        rows = json.loads((RUN / "metrics.json").read_text())
        keys = sorted((r["profile"], r["load"], r["repo"], r["seed"], r["strategy"]) for r in rows)
        if keys != sorted(product(PROFILES, LOADS, TRACES, SEEDS, STRATEGIES)):
            raise ValueError("Missing or duplicated cells")
        if any(r["escaped_defects"] for r in rows):
            raise ValueError("escaped defect")
        checked = consistency(rows)
        if (RUN / "summary.json").read_bytes() != encoded(summarize(rows)):
            raise ValueError("Summary regeneration mismatch")
        print(f"Verified load sweep: {len(rows)} cells; {checked} cells match the sealed candidate-tree run.")
        return
    if RUN.exists():
        raise FileExistsError(RUN)
    with ProcessPoolExecutor(args.jobs) as pool:
        rows = [r for block in pool.map(cell, product(PROFILES, LOADS, TRACES, SEEDS)) for r in block]
    consistency(rows)
    hashes = {str(p.relative_to(ROOT)): digest(p) for p in input_paths()}
    data_keys = [k for k in hashes if k.startswith("data/") or k.startswith("runs/")]
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    RUN.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=RUN.parent) as tmp:
        stage = Path(tmp) / RUN.name
        stage.mkdir()
        (stage / "metrics.json").write_bytes(encoded(rows))
        (stage / "summary.json").write_bytes(encoded(summarize(rows)))
        manifest = {
            "schema_version": "10.1", "run_id": RUN.name, "experiment": RUN.name,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit or "anonymous-reproduction",
            "python_version": platform.python_version(), "platform": platform.platform(),
            "command": "python3 eval/load_sweep/harness.py",
            "harness_sha256": sha256("".join(k + hashes[k] for k in sorted(hashes) if k not in data_keys).encode()).hexdigest(),
            "dataset_sha256": sha256("".join(k + hashes[k] for k in sorted(data_keys)).encode()).hexdigest(),
            "artifact_sha256": digest(stage / "metrics.json"), "seeds": SEEDS,
            "loads": LOADS, "duration_profiles": PROFILES, "strategies": STRATEGIES,
            "base_config": asdict(BASE), "record_count": len(rows), "inputs": hashes,
            "outputs": {p.name: digest(p) for p in stage.iterdir()}, "protocol": SPEC}
        (stage / "manifest.json").write_bytes(encoded(manifest))
        stage.rename(RUN)


if __name__ == "__main__":
    main()
