"""Run or verify the controlled exact-tree experiment from the repository root."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from hashlib import sha256
from itertools import product
import json
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from statistics import fmean
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.baselines_v8.harness_v8_baselines import (
    BASE, SEEDS, TRACES, TRACE_FILES, SRC_FILES, _load_repo,
)
from eval.baselines_v8.export_v8_baselines import paired_contrast
from eval.tree_faults.engine import STRATEGIES, run_tree

RUN = ROOT / "runs/v10_tree_controlled"
BASE_TREE = replace(BASE, semantic_conflict_prob=.005, persistent_conflict_share=1.)
CONDITIONS = {
    "nominal": BASE_TREE,
    "saturated": replace(BASE_TREE, velocity_multiplier=15.),
    "directory_proxy": replace(BASE_TREE, ground_truth_mode="independent_eval_coupling",
                               risk_correlation=0.),
    "uniform_null": replace(BASE_TREE, ground_truth_mode="uniform_pairs", risk_correlation=0.),
    "dense_stress": replace(BASE_TREE, semantic_conflict_prob=.18),
}
METRICS = ("merged_prs", "false_rejection_rate", "p95_latency_min",
           "ci_minutes_per_merged_pr", "stale_rechecks", "canceled_ci_minutes")
CONTRASTS = [
    ("StackedBatch-FilteredCone", "StackedBatch-FIFO"),
    ("StackedSingle-FilteredCone", "StackedSingle-FIFO"),
    ("SSMQ-FilteredCone", "FilteredCone-NoOverlapPromotion"),
    ("SSMQ-FilteredCone", "FIFOBatchRetry"),
]


def cell(spec):
    condition, repo, seed = spec
    g, fg, records = _load_repo(repo)
    result = []
    for strategy in STRATEGIES:
        m = run_tree(g, fg, records, strategy, CONDITIONS[condition], seed)
        if not m.merged_prs:
            raise ValueError("P95 and compute/merge undefined in an empty survivor set")
        row = dict(repo=repo, condition=condition, strategy=strategy, seed=seed)
        for name in (*METRICS, "escaped_defects", "rejected_prs", "clean_prs_total",
                     "rejected_persistent_conflict", "mean_root_batch_size",
                     "wasted_ci_runs", "total_ci_runs"):
            row[name] = getattr(m, name)
        result.append(row)
    return result


def summarize(rows):
    output = {}
    for condition in CONDITIONS:
        suite = [row for row in rows if row["condition"] == condition]
        output[condition] = {}
        for repo in ("pooled", *TRACES):
            sample = suite if repo == "pooled" else [r for r in suite if r["repo"] == repo]
            means = {s: {m: fmean(r[m] for r in sample if r["strategy"] == s)
                         for m in METRICS} for s in STRATEGIES}
            contrasts = {}
            for left, right in CONTRASTS:
                contrasts[f"{left} minus {right}"] = {
                    m: paired_contrast(sample, left, right, m) for m in METRICS}
            output[condition][repo] = {"means": means, "contrasts": contrasts}
    return output


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def input_paths():
    return [*TRACE_FILES, *SRC_FILES,
            *(ROOT / "eval/baselines_v8" / name for name in (
                "__init__.py", "engine.py", "specs.py", "export_v8_baselines.py",
                "harness_v8_baselines.py")),
            *sorted((ROOT / "eval/tree_faults").glob("*.py"))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=RUN)
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    dest = args.output
    if args.verify_only:
        manifest = json.loads((dest / "manifest.json").read_bytes())
        required = ("run_id", "timestamp_utc", "git_commit", "harness_sha256",
                    "dataset_sha256", "command", "seeds", "artifact_sha256")
        if missing := [k for k in required if not manifest.get(k)]:
            raise ValueError(f"Manifest lacks {missing}")
        if manifest["artifact_sha256"] != digest(dest / "metrics.json"):
            raise ValueError("artifact_sha256")
        for name, hashed in manifest["inputs"].items():
            if digest(ROOT / name) != hashed:
                raise ValueError(name)
        for name, hashed in manifest["outputs"].items():
            if digest(dest / name) != hashed:
                raise ValueError(name)
        rows = json.loads((dest / "metrics.json").read_bytes())
        keys = [(r["condition"],r["repo"],r["seed"],r["strategy"]) for r in rows]
        if sorted(keys) != sorted(product(CONDITIONS, TRACES, SEEDS, STRATEGIES)):
            raise ValueError("Missing or duplicated experiment cells")
        if (dest / "summary.json").read_bytes() != encoded(summarize(rows)):
            raise ValueError("Summary regeneration mismatch")
        print(f"Verified inputs, {len(rows)} cells, and regenerated paired summaries.")
        return
    if dest.exists():
        raise FileExistsError(dest)
    with ProcessPoolExecutor(args.jobs) as pool:
        rows = [row for block in pool.map(cell, product(CONDITIONS, TRACES, SEEDS))
                for row in block]
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / dest.name
        stage.mkdir()
        (stage / "metrics.json").write_bytes(encoded(rows))
        (stage / "summary.json").write_bytes(encoded(summarize(rows)))
        inputs = {str(p.relative_to(ROOT)): digest(p) for p in input_paths()}
        def combined(paths):
            return sha256("".join(str(p.relative_to(ROOT)) + inputs[str(p.relative_to(ROOT))]
                                  for p in sorted(paths)).encode()).hexdigest()
        try:
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                             stderr=subprocess.DEVNULL, text=True).strip()
        except (OSError, subprocess.CalledProcessError):
            commit = "anonymous-reproduction"
        manifest = {
            "schema_version": "10.0", "run_id": RUN.name, "experiment": RUN.name,
            "git_commit": commit, "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": platform.python_version(), "platform": platform.platform(),
            "command": "python3 eval/tree_faults/harness.py --output <run-directory>",
            "harness_sha256": combined([p for p in input_paths() if p not in TRACE_FILES]),
            "dataset_sha256": combined(TRACE_FILES),
            "artifact_sha256": digest(stage / "metrics.json"),
            "record_count": len(rows), "configs": {k: asdict(v) for k, v in CONDITIONS.items()},
            "inputs": inputs,
            "outputs": {p.name: digest(p) for p in stage.iterdir()},
            "seeds": SEEDS, "strategies": STRATEGIES, "repos": TRACES,
            "inference": "paired seed-block percentile bootstrap; pointwise 95% intervals; exploratory exact sign tests; fixed repositories",
            "fault_rate": "0.005 sparse synthetic primary scenario; 0.18 artificial dense stress. Pair sampling rates are not field estimates.",
            "units": "false_rejection_rate is a fraction of non-unary-defective arrivals; CI and latency in minutes"},
        (stage / "manifest.json").write_bytes(encoded(manifest[0]))
        stage.rename(dest)


if __name__ == "__main__":
    main()
