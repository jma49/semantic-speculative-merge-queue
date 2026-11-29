"""Matched-input rerun of the unstacked filtered-cone versus cone-off contrast (review change 9).

In the sealed runs SSMQ-FilteredCone and SSMQ-NoCone differ in more than
packing: the Beta-Binomial retry gate (_failure_risk) and the suspect ranker
(_rank_suspects) read each arm's own cone map, filtered co-change cones in one
arm and the unfiltered warm-up cones in the other. Two matched variants remove
that difference while leaving packing alone:

  SSMQ-FilteredCone|gate=unfiltered  filtered packing, gate/ranker on unfiltered cones
  SSMQ-NoCone|gate=filtered          no cone packing, gate/ranker on filtered cones

so (FilteredCone|gate=unfiltered - NoCone) and (FilteredCone - NoCone|gate=filtered)
are contrasts in which only packing differs. Both are reported beside the
unmatched contrast, with their paired difference from it.

Grid: placements {parametric, directory_proxy, uniform} x pair rates (default
0.005, 0.001, 0.0003; parameter --rates) x loads {trace, x1, x5, x15} plus the
dense 0.18 stress row at x5; 3 repositories x seeds 1001-1020; 12 +/- 2 minute
jobs. Cells whose configuration matches runs/v10_tree_controlled or
runs/v10_load_sweep must reproduce their merged count and P95 exactly.
"""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from eval.baselines_v8.export_v8_baselines import paired_contrast  # noqa: E402
from eval.v11 import common  # noqa: E402
from eval.v11.common import ROOT, SEEDS, mean  # noqa: E402

FC, NC = "SSMQ-FilteredCone", "SSMQ-NoCone"
FC_U, NC_F = FC + "|gate=unfiltered", NC + "|gate=filtered"
ARMS = (FC, NC, FC_U, NC_F)
LOADS = ("trace", "x1", "x5", "x15")
DENSE = ("parametric", 0.18, "x5")
METRICS = ("merged_prs", "false_rejection_rate", "p95_latency_min", "throughput_prs_per_hr",
           "ci_minutes_per_merged_pr")
CONTRASTS = {
    "unmatched: FilteredCone minus NoCone": (FC, NC),
    "matched on unfiltered gate/ranker inputs": (FC_U, NC),
    "matched on filtered gate/ranker inputs": (FC, NC_F),
    "change from matching (unfiltered inputs)": (FC_U, FC),
    "change from matching (filtered inputs)": (NC, NC_F),
}
FIELDS = ("merged_prs", "rejected_prs", "false_rejection_rate", "p50_latency_min", "p95_latency_min",
          "throughput_prs_per_hr", "ci_minutes_per_merged_pr", "stale_rechecks", "blame_attempts",
          "blame_one_step_hits", "rejected_defective", "rejected_persistent_conflict",
          "rejected_false_flaky", "total_ci_runs", "wasted_ci_runs", "sim_duration_hr")


def conditions(params):
    out = [(p, float(r), load) for p in common.PLACEMENTS for r in params["rates"] for load in LOADS]
    return out + [DENSE]


class MatchedArms(common.Experiment):
    default_run = "v11_matched_arms"
    command = "python3 eval/v11/matched_arms.py"
    description = __doc__.splitlines()[0]
    compress_rows = True
    parameter_defaults = {"rates": list(common.DEFAULT_RATES), "repos": list(common.DEFAULT_REPOS)}

    def grid(self, params):
        return [(c, repo, seed) for c in conditions(params) for repo in params["repos"] for seed in SEEDS]

    def key(self, row):
        return (row["placement"], row["rate"], row["load"], row["repo"], row["seed"], row["strategy"])

    def expected_keys(self, params):
        return [(*c, repo, seed, arm) for c, repo, seed in self.grid(params) for arm in ARMS]

    def cell(self, spec):
        (placement, rate, load), repo, seed = spec
        g, fg, records = common.load_trace_repo(repo)
        velocity = common.load_multiplier(load, repo)
        cfg = common.config(placement, rate, velocity)
        unfiltered = {pr.number: pr.impact_cone or frozenset(g.impact_cone(pr.files)) for pr in records}
        filtered = {pr.number: fg.impact_cone(pr.files) for pr in records}
        rows = []
        for arm in ARMS:
            strategy, _, gate = arm.partition("|gate=")
            gate_cones = {"": None, "unfiltered": unfiltered, "filtered": filtered}[gate]
            m, sim = common.simulate(g, fg, records, strategy, cfg, seed, gate_cones=gate_cones)
            row = dict(placement=placement, rate=rate, load=load, repo=repo, seed=seed, strategy=arm,
                       offered_prs_per_hr=velocity * common.BASELINE_ARRIVALS_PER_HR,
                       retries_single=sim.retries["single"], retries_multi=sim.retries["multi"],
                       **common.commit_stats(sim))
            row.update({k: getattr(m, k) for k in FIELDS})
            rows.append(row)
        return {"rows": rows}

    def summarize(self, rows, params):
        out = {}
        for c in conditions(params):
            label = "/".join(map(str, c))
            suite = [r for r in rows if (r["placement"], r["rate"], r["load"]) == c]
            block = {"means": {a: {m: mean(r[m] for r in suite if r["strategy"] == a)
                                   for m in (*METRICS, "retries_single", "retries_multi",
                                             "blame_attempts", "mean_commit_width")} for a in ARMS},
                     "contrasts": {}, "by_repo_contrasts": {}, "cells_with_changed_trajectory": {}}
            for name, (left, right) in CONTRASTS.items():
                block["contrasts"][name] = {m: paired_contrast(suite, left, right, m) for m in METRICS}
                block["by_repo_contrasts"][name] = {
                    repo: {m: paired_contrast([r for r in suite if r["repo"] == repo], left, right, m)
                           for m in ("p95_latency_min", "merged_prs")} for repo in params["repos"]}
            index = {(r["repo"], r["seed"], r["strategy"]): r for r in suite}
            for matched, plain in ((FC_U, FC), (NC_F, NC)):
                changed = sum(any(index[(repo, s, matched)][f] != index[(repo, s, plain)][f] for f in FIELDS)
                              for repo in params["repos"] for s in SEEDS)
                block["cells_with_changed_trajectory"][f"{matched} vs {plain}"] = {
                    "changed": changed, "cells": len(params["repos"]) * len(SEEDS)}
            out[label] = block
        return out

    def consistency(self, rows, params):
        tree = {(r["condition"], r["repo"], r["seed"], r["strategy"]): r
                for r in json.loads((ROOT / "runs/v10_tree_controlled/metrics.json").read_text())}
        load = {(r["load"], r["repo"], r["seed"], r["strategy"]): r
                for r in json.loads((ROOT / "runs/v10_load_sweep/metrics.json").read_text())
                if r["profile"] == "synthetic"}
        tree_map = {("parametric", 0.005, "x5"): "nominal", ("parametric", 0.005, "x15"): "saturated",
                    ("directory_proxy", 0.005, "x5"): "directory_proxy",
                    ("uniform", 0.005, "x5"): "uniform_null", DENSE: "dense_stress"}
        checked = 0
        for r in rows:
            if r["strategy"] not in (FC, NC):
                continue
            c = (r["placement"], r["rate"], r["load"])
            refs = []
            if c in tree_map:
                refs.append(tree[(tree_map[c], r["repo"], r["seed"], r["strategy"])])
            if c[:2] == ("parametric", 0.005) and (r["load"], r["repo"], r["seed"], r["strategy"]) in load:
                refs.append(load[(r["load"], r["repo"], r["seed"], r["strategy"])])
            for ref in refs:
                if (ref["merged_prs"], ref["p95_latency_min"]) != (r["merged_prs"], r["p95_latency_min"]):
                    raise ValueError(f"Disagrees with sealed run at {c}/{r['repo']}/{r['seed']}/{r['strategy']}")
                checked += 1
        return checked

    def inputs(self, params):
        return [*common.common_inputs(), Path(__file__), *(common.trace_path(r) for r in params["repos"]),
                ROOT / "runs/v10_tree_controlled/metrics.json", ROOT / "runs/v10_load_sweep/metrics.json"]


if __name__ == "__main__":
    MatchedArms().main()
