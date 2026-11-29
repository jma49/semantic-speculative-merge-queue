"""Candidate-tree fault semantics used by the v10 controlled experiment."""
import sys
import unittest
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from eval.tree_faults.engine import TreeTruth, tree_truth  # noqa: E402
from ssmq.simulator import GroundTruth  # noqa: E402


def truth():
    pairs = frozenset({(1, 2)})
    return TreeTruth(frozenset({4}), pairs, pairs, frozenset())


class TreeTruthTest(unittest.TestCase):
    def test_merged_a_blocks_later_conflicting_b(self):
        t = truth()
        # A (1) is already on mainline; B (2) is tested alone on top of it.
        self.assertEqual(t.culprits((2,), mainline=(1,)), (2,))
        # The same tree tested as one batch fails identically.
        self.assertTrue(t.culprits((1, 2)))

    def test_verdict_depends_only_on_candidate_tree(self):
        t = truth()
        for tree, expected in [((1, 2, 3), True), ((1, 3, 4), True), ((1, 3, 5), False)]:
            for roles in product(range(2), repeat=len(tree)):
                mainline = tuple(p for p, r in zip(tree, roles) if r == 0)
                members = tuple(p for p, r in zip(tree, roles) if r == 1)
                if not members:
                    continue
                self.assertEqual(bool(t.culprits(members, mainline)), expected,
                                 (tree, mainline, members))

    def test_broken_prefix_fails_innocent_members(self):
        t = truth()
        # Defective PR 4 sits in the speculative prefix, members are clean.
        self.assertEqual(t.culprits((5,), mainline=(4,)), (4,))

    def test_focal_members_reported_first(self):
        self.assertEqual(truth().culprits((2, 3), mainline=(1,)), (2,))

    def test_legacy_truth_is_promoted_to_tree_semantics(self):
        legacy = GroundTruth(frozenset(), frozenset({(1, 2)}))
        # Legacy semantics: transient pair passes once split across mainline.
        self.assertFalse(legacy.culprits((2,), (1,)))
        self.assertTrue(tree_truth(legacy).culprits((2,), (1,)))


if __name__ == "__main__":
    unittest.main()
