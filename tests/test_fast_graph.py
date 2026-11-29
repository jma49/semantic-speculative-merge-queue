"""FastDependencyGraph must reproduce the frozen DependencyGraph exactly."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from eval.baselines_v8.engine import _PR_FIELDS  # noqa: E402
from eval.warmup_expansion.fast_graph import FastDependencyGraph  # noqa: E402
from ssmq.graph import DependencyGraph  # noqa: E402
from ssmq.models import PRRecord  # noqa: E402


def records(path):
    rows = json.loads(path.read_text())
    return [PRRecord(**{**{k: v for k, v in r.items() if k in _PR_FIELDS}, "files": tuple(r["files"])})
            for r in rows]


class FastGraphTest(unittest.TestCase):
    def assert_same(self, prs, probes):
        slow, fast = DependencyGraph(prs), FastDependencyGraph(prs)
        self.assertEqual(slow._centrality, fast._centrality)
        for name in ("_centrality_scale", "_churn_scale", "_size_scale", "warmup_mean_risk"):
            self.assertEqual(getattr(slow, name), getattr(fast, name), name)
        for pr in probes:
            self.assertEqual(slow.risk_score(pr), fast.risk_score(pr))
            self.assertEqual(slow.impact_cone(pr.files), fast.impact_cone(pr.files))

    def test_frozen_traces(self):
        for name in ("kubernetes_kubernetes", "microsoft_TypeScript", "vercel_next_js"):
            path = ROOT / "data/traces" / f"{name}.json"
            prs = records(path)
            self.assert_same(prs[:50], prs[50:])

    def test_expansion_cohorts_moderate_horizon(self):
        for path in sorted((ROOT / "data/warmup_expansion").glob("*_*.json")):
            if path.name.endswith(".selection.json"):
                continue
            prs = sorted(records(path), key=lambda p: (p.merged_at, p.number))
            # W=200 window: largest horizon the frozen class builds quickly.
            self.assert_same(prs[550:750], prs[750:])


if __name__ == "__main__":
    unittest.main()
