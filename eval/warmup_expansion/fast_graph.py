"""Exact, faster construction of ssmq.graph.DependencyGraph for very large PRs.

The frozen constructor computes each path's cone separately. Paths with the
same two-level module and the same set of co-changing PRs have identical
cones, so one union per such class gives the same centrality values.
tests/test_fast_graph.py checks equality with the frozen class.
"""
from collections import defaultdict

from ssmq.graph import DependencyGraph, _module, _scale
from math import log1p


class FastDependencyGraph(DependencyGraph):
    def __init__(self, warmup=()):
        history = tuple(warmup)
        cochanges = defaultdict(list)
        modules = defaultdict(set)
        member_of = defaultdict(list)
        sets = []
        for index, pr in enumerate(history):
            files = frozenset(pr.files)
            sets.append(files)
            for path in sorted(files):
                cochanges[path].append(files)
                modules[_module(path)].add(path)
                member_of[path].append(index)
        self._cochanges = dict(cochanges)
        self._modules = dict(modules)
        sizes = {}
        self._centrality = {}
        for path in self._cochanges:
            key = (_module(path), tuple(member_of[path]))
            if key not in sizes:
                cone = {path}
                cone.update(self._modules.get(key[0], ()))
                for index in key[1]:
                    cone.update(sets[index])
                sizes[key] = len(cone)
            self._centrality[path] = sizes[key] - 1
        self._centrality_scale = _scale(map(log1p, self._centrality.values()))
        self._churn_scale = _scale(log1p(pr.additions + pr.deletions) for pr in history)
        self._size_scale = _scale(log1p(self._file_count(pr)) for pr in history)
        self.warmup_mean_risk = (sum(self.risk_score(pr) for pr in history) / len(history)
                                 if history else 0.5)
