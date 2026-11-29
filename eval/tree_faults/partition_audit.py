"""Check whether reassigning PRs within one candidate tree changes a CI verdict."""

from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from ssmq.simulator import GroundTruth


def candidate_fails(truth, mainline, prefix, members):
    tree = frozenset(mainline).union(prefix, members)
    return bool(tree & truth.defective_prs) or any(
        left in tree and right in tree for left, right in truth.conflicting_pairs
    )


def main():
    truth = GroundTruth(frozenset({4}), frozenset({(1, 2)}))
    joint = bool(truth.culprits((1, 2)))
    split = bool(truth.culprits((2,), (1,)))
    assert joint and not split, "legacy counterexample changed"
    cases = [
        ((1, 2, 3), True),   # interacting pair, innocent bystander
        ((1, 3, 4), True),   # unary defect
        ((1, 3, 5), False),  # clean tree
    ]
    checked = 0
    for tree, expected in cases:
        for roles in product(range(3), repeat=len(tree)):
            groups = [[pr for pr, role in zip(tree, roles) if role == i] for i in range(3)]
            if candidate_fails(truth, *groups) != expected:
                raise AssertionError((tree, groups, expected))
            checked += 1
    print(f"Legacy pair failed jointly={joint}, after split={split}.")
    print(f"Tree-level verdict matched expectation for all {checked} assignments.")


if __name__ == "__main__":
    main()
