"""Candidate-tree fault evaluation and controlled scheduling variants.

Only scheduling uses historical co-change information. CI evaluates the full
candidate, even when its only faulty PRs are in the speculative prefix.
"""
from dataclasses import replace
from functools import lru_cache

from eval.baselines_v8.engine import (
    ALL_V8_STRATEGIES, V7_CONTROL_STRATEGIES, _V8Simulation,
)
from ssmq.simulator import GroundTruth, _FAST_LANE_RISK, _Simulation, _validate


class TreeTruth(GroundTruth):
    """CI truth shared by all policies for a repository and environment seed."""

    @lru_cache(maxsize=128)
    def offenders(self, tree):
        found = set(tree.intersection(self.defective_prs))
        for pr in tree:
            if not tree.isdisjoint(self._persistent_neighbors.get(pr, ())):
                found.add(pr)
        return tuple(sorted(found))

    def culprits(self, members, mainline=()):
        offenders = self.offenders(frozenset(mainline).union(members))
        if not offenders:
            return ()
        # Report focal suspects if present; a broken speculative prefix still
        # fails even when every member of the current job is innocent.
        return tuple(n for n in members if n in offenders) or offenders


def tree_truth(truth):
    if isinstance(truth, TreeTruth):
        return truth
    return TreeTruth(truth.defective_prs, truth.conflicting_pairs,
                     truth.conflicting_pairs, truth.off_graph_pairs)


STACKED = ("StackedBatch-FIFO", "StackedBatch-FilteredCone",
           "StackedSingle-FIFO", "StackedSingle-FilteredCone")
NO_PROMOTION = "FilteredCone-NoOverlapPromotion"
STRATEGIES = tuple(ALL_V8_STRATEGIES) + STACKED + (NO_PROMOTION,)


class StackedExperiment(_V8Simulation):
    """Reuse prefix dispatch, cancellation, bisection and exact-tree commit."""

    def _take_predibatch(self):
        limit = self.config.max_batch_size
        if self.single:
            # Prefer the earliest ready PR disjoint from every pending stage.
            # At an empty train the head always proceeds. Fall back to FIFO
            # when every ready PR overlaps, keeping the same worker capacity.
            index = 0
            if self.filtering:
                busy = set()
                for stage in self.stages:
                    for number in stage.members:
                        busy.update(self.cones[number])
                index = next((i for i, n in enumerate(self.ready)
                              if busy.isdisjoint(self.cones[n])), 0)
            return (self.ready.pop(index),)
        selected = []
        used = set()
        for number in self.ready:
            if self.filtering and not used.isdisjoint(self.cones[number]):
                continue
            selected.append(number)
            used.update(self.cones[number])
            if len(selected) == limit:
                break
        taken = set(selected)
        self.ready = [n for n in self.ready if n not in taken]
        return tuple(selected)


class WithoutOverlapPromotion(_V8Simulation):
    """Keep the threshold-based risk lane; ignore remembered overlaps."""

    def _is_protected(self, number):
        return self.records[number].risk_score >= _FAST_LANE_RISK


def run_tree(graph, filtered_graph, records, strategy, cfg, seed, truth=None):
    records = list(records)
    _validate(cfg, records)
    if strategy in STACKED:
        sim = StackedExperiment(graph, records, "PRediBatch-RiskGroup", cfg, seed)
        sim.single = strategy.startswith("StackedSingle-")
        sim.filtering = strategy.endswith("-FilteredCone")
        sim.cones = {pr.number: filtered_graph.impact_cone(pr.files) for pr in records}
    elif strategy == NO_PROMOTION:
        sim = WithoutOverlapPromotion(graph, records, "SSMQ-FilteredCone", cfg,
                                      seed, filtered_graph)
    elif strategy in V7_CONTROL_STRATEGIES:
        sim = _Simulation(graph, records, strategy, cfg, seed)
    elif strategy in ALL_V8_STRATEGIES:
        sim = _V8Simulation(graph, records, strategy, cfg, seed, filtered_graph)
    else:
        raise ValueError(f"Unknown tree strategy {strategy}")
    sim.truth = tree_truth(sim.truth if truth is None else truth)
    metrics = sim.run()
    if sim.truth.offenders(frozenset(sim.merged_mainline)) or metrics.escaped_defects:
        raise RuntimeError(f"Unsafe merge under {strategy}")
    if metrics.merged_prs + metrics.rejected_prs != len(records):
        raise RuntimeError(f"Incomplete accounting under {strategy}")
    return replace(metrics, strategy=strategy)
