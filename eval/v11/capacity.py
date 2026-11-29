"""Check the analytical queue capacities against burst simulations and the sealed load sweep.

Bounds: eval/v11/capacity_bound.py. Burst load: velocity x100 (the 150 PRs of
each stream arrive within about 15 minutes), so every policy works from a
backlog and its service rate (PRs merged after the first commit per hour
between the first and last commit) estimates capacity.

Grids (all 17 candidate-tree policies; seeds 1001-1020; 3 repositories):
  duration x width:  d in {6, 12, 24} min (sigma = d/6), K in {1, 2, 4, 8, 16}, W = 8, D = 4
  workers x depth:   W in {1, 2, 4, 8, 16}, D in {2, 4, 8}, d = 12, sigma = 2, K = 8
                     (FIFOOutcomeTree omitted here: its frontier search makes W = 16 cells
                      take minutes each; it is covered by the first grid)
Fault regimes: fault-free (no defects, conflicts or flakes) and the nominal
fault model (unary defects 0.08, flakes 0.05, parametric pair conflicts at each
--rates value). The summary also places the sealed runs/v10_load_sweep
throughputs against the bounds for its three duration profiles.
"""
from pathlib import Path
import json
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from eval.baselines_v8.export_v8_baselines import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED  # noqa: E402
from eval.tree_faults.engine import STRATEGIES  # noqa: E402
from eval.v11 import common  # noqa: E402
from eval.v11.capacity_bound import bound  # noqa: E402
from eval.v11.common import ROOT, SEEDS, mean  # noqa: E402

BURST = 100.0
DK = [(d, d / 6.0, k, 8, 4) for d in (6.0, 12.0, 24.0) for k in (1, 2, 4, 8, 16)]
WD = [(12.0, 2.0, 8, w, depth) for w in (1, 2, 4, 8, 16) for depth in (2, 4, 8)]
POINTS = DK + [p for p in WD if p not in DK]
SLOW = "FIFOOutcomeTree"
DEFAULT_POINT = (12.0, 2.0, 8, 8, 4)


def strategies_at(point):
    return [s for s in STRATEGIES if point in DK or s != SLOW]


def regimes(params):
    return ["fault_free", *(f"faults@{float(r)}" for r in params["rates"])]


def regime_config(regime, point):
    d, sigma, k, w, depth = point
    shape = dict(ci_duration_min=d, ci_duration_std=sigma, max_batch_size=k, workers=w, max_spec_depth=depth)
    if regime == "fault_free":
        return common.config("parametric", 0.0, BURST, base_defect_rate=0.0, flaky_rate=0.0, **shape)
    return common.config("parametric", float(regime.split("@")[1]), BURST, **shape)


def block_mean_ci(values_by_block):
    """Mean of seed blocks (each averaging repositories) and its percentile bootstrap interval."""
    blocks = [mean(v) for v in values_by_block]
    rng = Random(BOOTSTRAP_SEED)
    boot = sorted(mean(rng.choices(blocks, k=len(blocks))) for _ in range(BOOTSTRAP_DRAWS))
    return {"mean": mean(blocks), "ci95": [boot[249], boot[9749]], "blocks": len(blocks)}


class Capacity(common.Experiment):
    default_run = "v11_capacity_bound"
    command = "python3 eval/v11/capacity.py"
    description = __doc__.splitlines()[0]
    compress_rows = True
    parameter_defaults = {"rates": list(common.DEFAULT_RATES), "repos": list(common.DEFAULT_REPOS)}

    def grid(self, params):
        return [(list(p), regime, repo, seed) for p in POINTS for regime in regimes(params)
                for repo in params["repos"] for seed in SEEDS]

    def key(self, row):
        return (tuple(row["point"]), row["regime"], row["repo"], row["seed"], row["strategy"])

    def expected_keys(self, params):
        return [(tuple(p), regime, repo, seed, s) for p, regime, repo, seed in self.grid(params)
                for s in strategies_at(tuple(p))]

    def cell(self, spec):
        point, regime, repo, seed = spec
        point = tuple(point)
        g, fg, records = common.load_trace_repo(repo)
        cfg = regime_config(regime, point)
        rows = []
        for strategy in strategies_at(point):
            m, sim = common.simulate(g, fg, records, strategy, cfg, seed)
            rows.append(dict(point=list(point), regime=regime, repo=repo, seed=seed, strategy=strategy,
                             merged_prs=m.merged_prs, makespan_hr=m.sim_duration_hr,
                             throughput_prs_per_hr=m.throughput_prs_per_hr,
                             runner_utilization=m.runner_utilization, **common.commit_stats(sim)))
        return {"rows": rows}

    def summarize(self, rows, params):
        repos = params["repos"]
        index = {self.key(r): r for r in rows}
        out = {"grid": {}, "load_sweep_check": self.load_sweep_check()}
        for point in POINTS:
            d, sigma, k, w, depth = point
            label = f"d={d:g},sigma={sigma:g},K={k},W={w},D={depth}"
            out["grid"][label] = {}
            for regime in regimes(params):
                block = {}
                for s in strategies_at(point):
                    cells = [[index[(point, regime, repo, seed, s)] for repo in repos] for seed in SEEDS]
                    rates = [[c["service_rate_prs_per_hr"] for c in blk] for blk in cells]
                    if any(x is None for blk in rates for x in blk):
                        raise ValueError(f"Fewer than two commits at {label}/{regime}/{s}")
                    width = mean(c["mean_commit_width"] for blk in cells for c in blk)
                    b = bound(s, d, sigma, k, w, depth, width)
                    service = block_mean_ci(rates)
                    block[s] = {"bound": b, "service_rate": service,
                                "mean_commit_width": width,
                                "ratio_to_nominal": service["mean"] / b["nominal"],
                                "ratio_to_strict": service["mean"] / b["strict"],
                                "ratio_to_width_adjusted": service["mean"] / b["width_adjusted"],
                                "max_cell_ratio_to_strict": max(x for blk in rates for x in blk) / b["strict"],
                                "throughput": block_mean_ci([[c["throughput_prs_per_hr"] for c in blk]
                                                             for blk in cells])}
                out["grid"][label][regime] = block
        return out

    @staticmethod
    def load_sweep_check():
        """Sealed load-sweep throughput against the bound of each duration profile (K=8, W=8, D=4)."""
        summary = json.loads((ROOT / "runs/v10_load_sweep/summary.json").read_text())
        out = {}
        for profile, (d, sigma) in summary["duration_profiles"].items():
            out[profile] = {}
            loads = [l for l in summary[profile]]
            offered = {l: mean(summary[profile][l]["offered_prs_per_hr"].values()) for l in loads}
            loads.sort(key=lambda l: offered[l])
            for s, values in summary[profile][loads[0]]["means"].items():
                b = bound(s, d, sigma, 8, 8, 4)
                series = []
                onset = None
                for l in loads:
                    m = summary[profile][l]["means"][s]
                    demand = offered[l] * m["merged_prs"] / 150.0  # accepted-PR arrival rate
                    keeps_up = m["throughput_prs_per_hr"] >= 0.9 * demand
                    if onset is None and not keeps_up:
                        onset = l
                    series.append({"load": l, "offered_prs_per_hr": offered[l],
                                   "accepted_demand_prs_per_hr": demand,
                                   "throughput_prs_per_hr": m["throughput_prs_per_hr"],
                                   "drain_hr": m["drain_hr"], "keeps_up": keeps_up})
                top = series[-1]["throughput_prs_per_hr"]
                out[profile][s] = {"bound": b, "series": series, "first_load_falling_behind": onset,
                                   "max_load_throughput_over_nominal_bound": top / b["nominal"]}
        return out

    def inputs(self, params):
        return [*common.common_inputs(), Path(__file__), ROOT / "eval/v11/capacity_bound.py",
                *(common.trace_path(r) for r in params["repos"]), ROOT / "runs/v10_load_sweep/summary.json"]


if __name__ == "__main__":
    Capacity().main()
