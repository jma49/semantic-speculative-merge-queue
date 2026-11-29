"""Preregistered warm-up horizon sweep on a fixed 250-PR evaluation suffix (protocol.json)."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import platform
from statistics import fmean
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
from eval.baselines_v8.engine import FilteredConeGraph, _PR_FIELDS  # noqa: E402
from eval.baselines_v8.export_v8_baselines import paired_contrast  # noqa: E402
from eval.baselines_v8.harness_v8_baselines import BASE  # noqa: E402
from eval.tree_faults.engine import run_tree, tree_truth  # noqa: E402
from eval.warmup_expansion.fast_graph import FastDependencyGraph as DependencyGraph  # noqa: E402
from ssmq.models import PRRecord  # noqa: E402
from ssmq.simulator import build_ground_truth  # noqa: E402

HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "protocol.json").read_text())
DATA = ROOT / "data/warmup_expansion"
RUN = ROOT / "runs/v10_warmup_expansion"
REPOS = {"kubernetes": "kubernetes_kubernetes", "typescript": "microsoft_TypeScript",
         "nextjs": "vercel_next.js"}
SUFFIX = SPEC["evaluation_suffix"]
HORIZONS = tuple(SPEC["warmup_preceding_suffix"])
SEEDS = list(range(SPEC["seeds"][0], SPEC["seeds"][1] + 1))
POLICIES = tuple(SPEC["policies"])
CFG = replace(BASE, ground_truth_mode="independent_eval_coupling", risk_correlation=0.,
              base_defect_rate=.08, semantic_conflict_prob=.005, persistent_conflict_share=1.,
              flaky_rate=.05, velocity_multiplier=5., workers=8, max_batch_size=8, max_spec_depth=4)
METRICS = ("merged_prs", "false_rejection_rate", "p95_latency_min", "ci_minutes_per_merged_pr",
           "stale_rechecks", "canceled_ci_minutes")


def load(repo, horizon, per_hour=6.0):
    rows = json.loads((DATA / f"{REPOS[repo]}.json").read_text())
    if len(rows) != 1000 or len({r["number"] for r in rows}) != 1000:
        raise ValueError(f"{repo}: cohort must contain 1000 distinct PRs")
    dated = sorted(((datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")),
                     PRRecord(**{**{k: v for k, v in r.items() if k in _PR_FIELDS},
                                 "files": tuple(r["files"])})) for r in rows),
                   key=lambda item: (item[0], item[1].number))
    warm, evaluation = dated[-(SUFFIX + horizon):-SUFFIX], dated[-SUFFIX:]
    graph = DependencyGraph(pr for _, pr in warm)
    filtered = FilteredConeGraph(pr for _, pr in warm)
    start = evaluation[0][0]
    span = (evaluation[-1][0] - start).total_seconds()
    target = (len(evaluation) - 1) * 60.0 / per_hour
    records = [replace(pr, arrival_min=((t - start).total_seconds() / span if span else 0.) * target,
                       impact_cone=frozenset(graph.impact_cone(pr.files)), risk_score=graph.risk_score(pr))
               for t, pr in evaluation]
    return graph, filtered, records


def cell(spec):
    repo, seed = spec
    rows, truth0, density = [], None, {}
    for horizon in HORIZONS:
        graph, filtered, records = load(repo, horizon)
        truth = tree_truth(build_ground_truth(graph, records, CFG, seed))
        key = (truth.defective_prs, truth.conflicting_pairs)
        if truth0 is None:
            truth0 = key
        elif key != truth0:
            raise RuntimeError("Ground truth changed with warm-up horizon")
        cones = {pr.number: filtered.impact_cone(pr.files) for pr in records}
        pairs = list(combinations(sorted(cones), 2))
        overlap = {p for p in pairs if not cones[p[0]].isdisjoint(cones[p[1]])}
        injected = truth.conflicting_pairs
        density[horizon] = {"overlap_share": len(overlap) / len(pairs),
                            "injected_pairs": len(injected),
                            "recall": (len(injected & overlap) / len(injected)) if injected else None}
        for policy in POLICIES:
            m = run_tree(graph, filtered, records, policy, CFG, seed, truth=truth)
            rows.append(dict(repo=repo, seed=seed, horizon=horizon, policy=policy,
                             strategy=f"{policy}@{horizon}",
                             **{k: getattr(m, k) for k in (*METRICS, "rejected_prs", "clean_prs_total",
                                                           "escaped_defects", "wasted_ci_runs",
                                                           "total_ci_runs")}))
    for horizon in HORIZONS:
        for row in rows:
            if row["horizon"] == horizon and row["policy"] == POLICIES[0]:
                row.update({f"cone_{k}": v for k, v in density[horizon].items()})
    return rows


def summarize(rows):
    fifo, filt = POLICIES
    out = {}
    for repo in ("pooled", *REPOS):
        sample = rows if repo == "pooled" else [r for r in rows if r["repo"] == repo]
        block = {"means": {}, "filtered_minus_fifo": {}, "filtered_minus_filtered_at_50": {},
                 "cone": {}}
        for h in HORIZONS:
            for p in POLICIES:
                block["means"][f"{p}@{h}"] = {m: fmean(r[m] for r in sample if r["strategy"] == f"{p}@{h}")
                                              for m in METRICS}
            block["filtered_minus_fifo"][h] = {m: paired_contrast(sample, f"{filt}@{h}", f"{fifo}@{h}", m)
                                               for m in METRICS}
            if h != HORIZONS[0]:
                block["filtered_minus_filtered_at_50"][h] = {
                    m: paired_contrast(sample, f"{filt}@{h}", f"{filt}@{HORIZONS[0]}", m) for m in METRICS}
            cone_rows = [r for r in sample if r["strategy"] == f"{fifo}@{h}"]
            recalls = [r["cone_recall"] for r in cone_rows if r["cone_recall"] is not None]
            block["cone"][h] = {"overlap_share": fmean(r["cone_overlap_share"] for r in cone_rows),
                                "mean_injected_pairs": fmean(r["cone_injected_pairs"] for r in cone_rows),
                                "mean_recall": fmean(recalls) if recalls else None}
        out[repo] = block
    return out


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def input_paths():
    return [*(DATA / f"{s}.json" for s in REPOS.values()), *(DATA / f"{s}.selection.json" for s in REPOS.values()),
            HERE / "protocol.json", HERE / "fetch.py", Path(__file__).resolve(),
            *sorted((ROOT / "src/ssmq").glob("*.py")), *sorted((ROOT / "eval/tree_faults").glob("*.py")),
            *(ROOT / "eval/baselines_v8" / n for n in ("engine.py", "export_v8_baselines.py",
                                                     "harness_v8_baselines.py", "specs.py"))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--jobs", type=int, default=8)
    args = parser.parse_args()
    if args.verify_only:
        manifest = json.loads((RUN / "manifest.json").read_text())
        for name, hashed in manifest["inputs"].items():
            if digest(ROOT / name) != hashed:
                raise ValueError(name)
        if manifest["artifact_sha256"] != digest(RUN / "metrics.json"):
            raise ValueError("metrics hash")
        rows = json.loads((RUN / "metrics.json").read_text())
        keys = sorted((r["repo"], r["seed"], r["horizon"], r["policy"]) for r in rows)
        if keys != sorted(product(REPOS, SEEDS, HORIZONS, POLICIES)):
            raise ValueError("Missing or duplicated cells")
        if (RUN / "summary.json").read_bytes() != encoded(summarize(rows)):
            raise ValueError("Summary regeneration mismatch")
        print(f"Verified warm-up expansion: {len(rows)} cells.")
        return
    if RUN.exists():
        raise FileExistsError(RUN)
    with ProcessPoolExecutor(args.jobs) as pool:
        rows = [r for block in pool.map(cell, product(REPOS, SEEDS)) for r in block]
    for r in rows:
        if r["escaped_defects"]:
            raise RuntimeError("escaped defect")
    hashes = {str(p.relative_to(ROOT)): digest(p) for p in input_paths()}
    data_keys = [k for k in hashes if k.startswith("data/")]
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    with TemporaryDirectory(dir=RUN.parent) as tmp:
        stage = Path(tmp) / RUN.name
        stage.mkdir()
        (stage / "metrics.json").write_bytes(encoded(rows))
        (stage / "summary.json").write_bytes(encoded(summarize(rows)))
        manifest = {
            "schema_version": "10.0", "run_id": RUN.name, "experiment": RUN.name,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit or "anonymous-reproduction",
            "python_version": platform.python_version(), "platform": platform.platform(),
            "command": "python3 eval/warmup_expansion/harness.py",
            "harness_sha256": sha256("".join(k + hashes[k] for k in sorted(hashes) if k not in data_keys).encode()).hexdigest(),
            "dataset_sha256": sha256("".join(k + hashes[k] for k in sorted(data_keys)).encode()).hexdigest(),
            "artifact_sha256": digest(stage / "metrics.json"), "seeds": SEEDS, "horizons": HORIZONS,
            "policies": POLICIES, "record_count": len(rows), "inputs": hashes,
            "protocol": SPEC}
        (stage / "manifest.json").write_bytes(encoded(manifest))
        stage.rename(RUN)


if __name__ == "__main__":
    main()
