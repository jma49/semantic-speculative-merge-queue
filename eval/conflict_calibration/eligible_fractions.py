"""EXPLORATORY: fraction of within-stream PR pairs that are eligible for a sampled pair conflict under the three
simulator placements (read-only use of src/ssmq; mirrors simulator.build_ground_truth eligibility exactly):
nominal = unfiltered impact cones overlap; directory_proxy = share a parent directory; uniform = all pairs."""
import json, sys
from itertools import combinations
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "src"))
from eval.baselines_v8.harness_v8_baselines import TRACES, _load_repo
out = {}
for repo in TRACES:
    g, fg, records = _load_repo(repo)
    cones = {r.number: r.impact_cone or frozenset(g.impact_cone(r.files)) for r in records}
    parents = {r.number: {p.rpartition("/")[0] for p in r.files} for r in records}
    pairs = list(combinations(sorted(cones), 2))
    out[repo] = {"stream_prs": len(records), "pairs": len(pairs),
                 "nominal_cone_overlap": sum(not cones[a].isdisjoint(cones[b]) for a, b in pairs) / len(pairs),
                 "directory_proxy": sum(not parents[a].isdisjoint(parents[b]) for a, b in pairs) / len(pairs),
                 "uniform": 1.0}
    print(repo, out[repo])
(ROOT / "data/conflict_calibration_explore/eligible_fractions.json").write_text(json.dumps(out, indent=1))
