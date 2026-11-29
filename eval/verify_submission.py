"""Check the simulation, policy baselines, and observed public queue evidence offline."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from export_v8_displays import export_v8

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true", required=True)
    parser.parse_args()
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
