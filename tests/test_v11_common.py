"""The instrumented wrapper must reproduce the sealed engine exactly."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from eval.tree_faults.engine import STRATEGIES, run_tree  # noqa: E402
from eval.v11 import common  # noqa: E402


class InstrumentedEquivalence(unittest.TestCase):
    def test_matches_run_tree_for_every_strategy(self):
        g, fg, records = common.load_trace_repo("nextjs")
        for placement in ("parametric", "directory_proxy"):
            cfg = common.config(placement, 0.005, 5.0)
            for strategy in STRATEGIES:
                expected = run_tree(g, fg, records, strategy, cfg, 1003)
                got, sim = common.simulate(g, fg, records, strategy, cfg, 1003)
                self.assertEqual(expected, got, strategy)
                self.assertEqual(sum(len(m) for _, m in sim.commit_log), got.merged_prs)
                self.assertEqual(len(sim.reject_log), got.rejected_prs)
                causes = [c for _, _, c in sim.reject_log]
                self.assertEqual(causes.count("false"), got.rejected_false_flaky)
                self.assertEqual(causes.count("defective"), got.rejected_defective)

    def test_default_gate_inputs_equal_packing_cones(self):
        g, fg, records = common.load_trace_repo("kubernetes")
        cfg = common.config("parametric", 0.005, 15.0)
        for strategy in ("SSMQ-FilteredCone", "SSMQ-NoCone"):
            plain, sim = common.simulate(g, fg, records, strategy, cfg, 1001)
            same, _ = common.simulate(g, fg, records, strategy, cfg, 1001, gate_cones=dict(sim.cones))
            self.assertEqual(plain, same)

    def test_reproduces_sealed_tree_cells(self):
        rows = json.loads((ROOT / "runs/v10_tree_controlled/metrics.json").read_text())
        index = {(r["condition"], r["repo"], r["seed"], r["strategy"]): r for r in rows}
        g, fg, records = common.load_trace_repo("typescript")
        for condition, placement in (("nominal", "parametric"), ("uniform_null", "uniform")):
            cfg = common.config(placement, 0.005, 5.0)
            for strategy in ("SSMQ-FilteredCone", "SSMQ-NoCone", "StackedBatch-FilteredCone"):
                got, _ = common.simulate(g, fg, records, strategy, cfg, 1007)
                ref = index[(condition, "typescript", 1007, strategy)]
                self.assertEqual((ref["merged_prs"], ref["p95_latency_min"]),
                                 (got.merged_prs, got.p95_latency_min))

    def test_cohort_loader_matches_warmup_harness(self):
        from eval.warmup_expansion.harness import load
        g0, _, rec0 = load("kubernetes", 200)
        g1, _, rec1 = common.load_cohort("kubernetes", 200)
        self.assertEqual(rec0, rec1)
        self.assertEqual(g0._centrality, g1._centrality)


if __name__ == "__main__":
    unittest.main()
