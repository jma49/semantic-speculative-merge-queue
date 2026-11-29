"""Interference predictors for the predictor sweep (review changes 8 and P3-b).

Every predictor is learned from the warm-up PRs only and exposes
impact_cone(files) -> frozenset; two PRs are predicted to interfere when their
cones intersect. The grid separates the two changes bundled in the sealed
filtered cone (dropping warm-up PRs above a file cap, and dropping two-level
directory cliques):

  files_only              touched files only (no history)
  cochange_m{M}_s{S}      FilteredConeGraph(max_files=M, min_support=S); 'minf' = no cap.
                          cochange_m20_s1 is the sealed SSMQ-FilteredCone predictor.
  cochange_m20_s1+dir     the sealed filter plus two-level directory cliques
  dir_only                touched files plus two-level directory cliques
  full_v7                 unfiltered co-change cliques plus directory cliques (the SSMQ / v7 cone)
"""
from collections import defaultdict
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from eval.v11 import common  # noqa: E402,F401  (sets import paths)
from ssmq.graph import _module  # noqa: E402

MAX_FILES = (5, 10, 20, 50, 100, None)
MIN_SUPPORT = (1, 2, 3)
NO_CAP = 10 ** 9
SEALED = "cochange_m20_s1"


class FastFilteredCone:
    """Exact, lazily evaluated equivalent of eval/baselines_v8/engine.py:FilteredConeGraph.

    FilteredConeGraph materializes every co-changed file pair, which is
    quadratic in PR size (a 3,000-file warm-up PR alone yields 4.5 million
    pairs once the file cap is lifted). Here the neighbours of a path are the
    files of the kept warm-up PRs containing it whose co-change count reaches
    min_support; cones are identical (tests/test_v11_predictors.py)."""

    def __init__(self, warmup, *, max_files=20, min_support=1):
        self.max_files, self.min_support = max_files, min_support
        self._sets = []
        index = defaultdict(list)
        for pr in warmup:
            files = frozenset(pr.files)
            if len(files) > max_files:
                continue
            for path in files:
                index[path].append(len(self._sets))
            self._sets.append(files)
        self._index = dict(index)

    def impact_cone(self, files):
        cone = set(files)
        if self.min_support <= 1:
            # Union of every kept warm-up PR that shares a file (no per-path cache: neighbour
            # sets of paths in very large PRs would not fit in memory).
            for i in sorted({i for path in cone for i in self._index.get(path, ())}):
                cone.update(self._sets[i])
            return frozenset(cone)
        for path in list(cone):
            counts = defaultdict(int)
            for i in self._index.get(path, ()):
                for other in self._sets[i]:
                    counts[other] += 1
            cone.update(q for q, c in counts.items() if c >= self.min_support)
        return frozenset(cone)


class FilesOnly:
    def impact_cone(self, files):
        return frozenset(files)


class DirectoryCliques:
    """Touched files plus every warm-up path in the same two-level directory."""

    def __init__(self, warmup):
        modules = defaultdict(set)
        for pr in warmup:
            for path in pr.files:
                modules[_module(path)].add(path)
        self._modules = {k: frozenset(v) for k, v in modules.items()}

    def impact_cone(self, files):
        cone = set(files)
        for path in files:
            cone.update(self._modules.get(_module(path), ()))
        return frozenset(cone)


class Union:
    def __init__(self, *parts):
        self.parts = parts

    def impact_cone(self, files):
        cone = set()
        for part in self.parts:
            cone.update(part.impact_cone(files))
        return frozenset(cone)


class Full:
    """The unfiltered warm-up DependencyGraph cone (co-change and directory cliques)."""

    def __init__(self, graph, records=()):
        self.graph = graph
        # Evaluation records already carry this cone (loader); reuse it instead of a second copy.
        self._known = {tuple(pr.files): pr.impact_cone for pr in records if pr.impact_cone}

    def impact_cone(self, files):
        known = self._known.get(tuple(files))
        return known if known is not None else frozenset(self.graph.impact_cone(files))


def names():
    out = ["files_only"]
    out += [f"cochange_m{'inf' if m is None else m}_s{s}" for m in MAX_FILES for s in MIN_SUPPORT]
    return out + [SEALED + "+dir", "dir_only", "full_v7"]


def build(name, graph, warmup, records=()):
    if name == "files_only":
        return FilesOnly()
    if name == "dir_only":
        return Union(FilesOnly(), DirectoryCliques(warmup))
    if name == "full_v7":
        return Full(graph, records)
    if name.endswith("+dir"):
        return Union(build(name[:-4], graph, warmup, records), DirectoryCliques(warmup))
    m, s = name[len("cochange_m"):].split("_s")
    return FastFilteredCone(warmup, max_files=NO_CAP if m == "inf" else int(m), min_support=int(s))
