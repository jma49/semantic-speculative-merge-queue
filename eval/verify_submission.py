"""Check the simulation, policy baselines, and observed public queue evidence offline."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "eval"), str(ROOT)]  # also under python -I, which omits the script directory
from export_v8_displays import export_v8  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true", required=True)
    parser.add_argument("--full-resimulation", action="store_true",
                        help="also re-run every cell of the v11 simulation runs and compare byte for byte "
                             "(about 6 CPU-hours; see README)")
    args = parser.parse_args()
    # Evidence the manuscript no longer cites (the eight-day queue audit, and simulations under the
    # superseded batch-membership fault model) stays verifiable in the repository. The anonymous
    # review package omits it, and its checks then do not apply.
    legacy = all((ROOT / p).exists() for p in ("data/queue_events_v8", "runs/v8_baselines", "runs/v9_sensitivity"))
    checks = [
        ("eval/verify_v7.py", "--verify-only"),
        *((("eval/sensitivity_v9/verify_v9_sensitivity.py", "--verify-only"),
           ("eval/baselines_v8/verify_v8_baselines.py", "--verify-only"),
           ("eval/historical_ci/verify_historical_ci.py", "--verify-only"),
           ("eval/queue_events_v8/verify_queue_events.py",)) if legacy else ()),
        ("eval/tree_faults/harness.py", "--verify-only"),
        ("eval/tree_faults/partition_audit.py",),
        ("eval/tree_faults/report.py", "--check"),
        ("eval/queue30/analyze.py", "--verify-only"),
        ("eval/warmup_expansion/harness.py", "--verify-only"),
        ("eval/warmup_expansion/report.py", "--check"),
        ("eval/load_sweep/harness.py", "--verify-only"),
        ("eval/export_v10_displays.py", "--check"),
        ("-m", "unittest", "tests.test_tree_faults", "tests.test_fast_graph", "tests.test_v10_displays"),
    ]
    # Generalization and robustness runs (reports/generalization_v11.md). A review package that is not yet
    # updated to cite them omits all five; a partial set is an error.
    v11_runs = ("v11_matched_arms", "v11_capacity_bound", "v11_latency_export", "v11_predictor_sweep",
                "v11_bugsjs_express")
    present = [r for r in v11_runs if (ROOT / "runs" / r).exists()]
    if present and len(present) != len(v11_runs):
        raise SystemExit(f"Incomplete v11 evidence: missing {sorted(set(v11_runs) - set(present))}")
    resim = ("--resimulate",) if args.full_resimulation else ()
    checks += [] if not present else [
        *(("eval/v11/" + name, "--verify-only", *resim) for name in (
            "matched_arms.py", "capacity.py", "latency_export.py", "predictor_sweep.py")),
        ("eval/bugsjs_v11/harness.py", "--verify-only"),
        ("eval/v11/report.py", "--check"),
        ("-m", "unittest", "tests.test_v11_common", "tests.test_v11_predictors", "tests.test_v11_bugsjs"),
    ]
    if (ROOT / "AI_USAGE.md").exists():  # the anonymous package omits the provenance log
        checks.append(("scripts/gen_ai_disclosure.py", "--check"))
    env = dict(os.environ, PYTHONPATH=str(ROOT), PYTHONDONTWRITEBYTECODE="1")
    for check in checks:
        subprocess.run([sys.executable, "-B", *check], cwd=ROOT, env=env, check=True)

    if not legacy:
        print("Superseded evidence not packaged; skipped its run and display checks.")
        return
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        export_v8(ROOT, stage)
        for artifact in stage.rglob("*"):
            if artifact.is_file() and artifact.read_bytes() != (ROOT / artifact.relative_to(stage)).read_bytes():
                raise ValueError(f"Stale manuscript display: {artifact.relative_to(stage)}")


if __name__ == "__main__":
    main()
