"""The lazy co-change predictor must equal the sealed FilteredConeGraph exactly."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from eval.baselines_v8.engine import FilteredConeGraph  # noqa: E402
from eval.v11 import common, predictors  # noqa: E402


class FastFilteredConeTest(unittest.TestCase):
    def check(self, warm, probes, max_files, min_support):
        slow = FilteredConeGraph(warm, max_files=max_files, min_support=min_support)
        fast = predictors.FastFilteredCone(warm, max_files=max_files, min_support=min_support)
        for pr in probes:
            self.assertEqual(slow.impact_cone(pr.files), fast.impact_cone(pr.files))

    def test_cohort_settings(self):
        for repo in ("kubernetes", "nextjs"):
            _, warm, records = common.load_cohort(repo, 200)
            for m in (5, 20, 100):
                for s in (1, 2, 3):
                    self.check(warm, records, m, s)

    def test_uncapped_small_history(self):
        _, warm, records = common.load_cohort("kubernetes", 200)
        self.check(warm, records, predictors.NO_CAP, 1)
        self.check(warm, records, predictors.NO_CAP, 2)

    def test_sealed_name_builds_sealed_cones(self):
        g, warm, records = common.load_cohort("nextjs", 750)
        sealed = predictors.build(predictors.SEALED, g, warm)
        reference = FilteredConeGraph(warm)
        self.assertTrue(all(sealed.impact_cone(p.files) == reference.impact_cone(p.files) for p in records))

    def test_names(self):
        self.assertEqual(len(predictors.names()), 22)
        self.assertIn(predictors.SEALED, predictors.names())


if __name__ == "__main__":
    unittest.main()
