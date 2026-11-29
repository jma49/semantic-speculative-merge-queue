"""Eligible-pair fractions f_elig of the simulator's three conflict placements on the frozen streams (read-only use
of src/ssmq and the existing loaders; mirrors simulator.build_ground_truth eligibility exactly):
nominal_cone_overlap = unfiltered impact cones overlap; directory_proxy = share a parent directory; uniform = 1.

Streams: the 150-PR evaluation streams of data/traces (kubernetes, typescript, nextjs) via the v8 loader, and for
each selected calibration repository the last 250 PRs of data/calibration/traces/<stem>.json with the preceding
750 PRs as the co-change warm-up (eval/warmup_expansion/harness.py loading convention).
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

SUFFIX, WARM = 250, 750


def fractions(numbers, cones, parents):
    pairs = list(combinations(sorted(numbers), 2))
    n = len(pairs)
    return {"stream_prs": len(numbers), "pairs": n,
            "nominal_cone_overlap": sum(1 for a, b in pairs if not cones[a].isdisjoint(cones[b])) / n,
            "directory_proxy": sum(1 for a, b in pairs if not parents[a].isdisjoint(parents[b])) / n,
            "uniform": 1.0}


def existing_streams():
    from eval.baselines_v8.harness_v8_baselines import TRACES, _load_repo
    out = {}
    for repo in TRACES:
        g, _, records = _load_repo(repo)
        cones = {r.number: r.impact_cone or frozenset(g.impact_cone(r.files)) for r in records}
        parents = {r.number: {p.rpartition("/")[0] for p in r.files} for r in records}
        out[repo] = {**fractions(list(cones), cones, parents), "source": f"data/traces ({TRACES[repo]})"}
    return out


def calibration_stream(path: Path):
    from eval.warmup_expansion.fast_graph import FastDependencyGraph
    rows = json.loads(path.read_text())
    if len(rows) != 1000 or len({r["number"] for r in rows}) != 1000:
        raise ValueError(f"{path}: trace must contain 1000 distinct PRs")
    dated = sorted(rows, key=lambda r: (datetime.fromisoformat(r["merged_at"].replace("Z", "+00:00")), r["number"]))
    warm, ev = dated[-(SUFFIX + WARM):-SUFFIX], dated[-SUFFIX:]

    from eval.baselines_v8.engine import _PR_FIELDS
    from ssmq.models import PRRecord
    rec = lambda r: PRRecord(**{**{k: v for k, v in r.items() if k in _PR_FIELDS}, "files": tuple(r["files"])})  # noqa: E731
    graph = FastDependencyGraph(rec(r) for r in warm)
    cones = {r["number"]: frozenset(graph.impact_cone(tuple(r["files"]))) for r in ev}
    parents = {r["number"]: {p.rpartition("/")[0] for p in r["files"]} for r in ev}
    return {**fractions(list(cones), cones, parents), "source": str(path.relative_to(ROOT)),
            "warmup_prs": len(warm)}
