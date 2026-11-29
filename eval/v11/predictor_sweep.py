"""Predictor sweep on the 1,000-PR cohorts (review change 8).

Predictors (eval/v11/predictors.py): touched files only; filtered co-change
cones over max_files in {5, 10, 20, 50, 100, no cap} x min_support in {1, 2, 3};
the sealed filter (20, 1) with directory cliques added; directory cliques
alone; and the unfiltered v7 cone. Warm-up W in {200, 750} preceding the fixed
250-PR evaluation suffix (data/warmup_expansion format; any cohort file can be
named with --repos).

Ground truth is never generated from a predictor's graph: directory-proxy
pairs (both PRs touch a common immediate parent directory) and uniform pairs,
each at the pair rates --rates (default 0.005, 0.001, 0.0003), with unary
defects 0.08 and flakes 0.05; it is identical across W and predictors for a
(repository, placement, rate, seed). Loads: 30 PRs/h (x5, as in
runs/v10_warmup_expansion) and 6 PRs/h (x1).

Per predictor: overlap share of all suffix pairs, mean cone size, and pooled
precision and recall against the injected pairs (denominators reported).
Contrasts (paired seed blocks, 20 seeds): StackedBatch with the predictor
minus StackedBatch-FIFO; SSMQ-FilteredCone with the predictor (packing, gate
and ranker all read it) minus FIFOBatchRetry and minus SSMQ-NoCone. Cells at
W in {200, 750}, directory proxy, 0.005, x5 for the sealed predictor must
reproduce runs/v10_warmup_expansion exactly.
"""
from itertools import combinations
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from eval.baselines_v8.export_v8_baselines import paired_contrast  # noqa: E402
from eval.v11 import common, predictors  # noqa: E402
from eval.v11.common import ROOT, SEEDS, mean  # noqa: E402
from eval.warmup_expansion.harness import CFG as WARMUP_CFG  # noqa: E402
from ssmq.simulator import build_ground_truth  # noqa: E402

HORIZONS = (200, 750)
PLACEMENTS = ("directory_proxy", "uniform")
LOADS = ("x5", "x1")
BASELINES = ("StackedBatch-FIFO", "FIFOBatchRetry", "SSMQ-NoCone")
ARMS = ("StackedBatch-FilteredCone", "SSMQ-FilteredCone")
METRICS = ("merged_prs", "false_rejection_rate", "p95_latency_min", "ci_minutes_per_merged_pr")
FIELDS = ("merged_prs", "rejected_prs", "false_rejection_rate", "p95_latency_min", "ci_minutes_per_merged_pr",
          "throughput_prs_per_hr", "stale_rechecks")
CONTRASTS = (("stacked", "StackedBatch-FilteredCone", "StackedBatch-FIFO"),
             ("unstacked_vs_fifo", "SSMQ-FilteredCone", "FIFOBatchRetry"),
             ("unstacked_vs_nocone", "SSMQ-FilteredCone", "SSMQ-NoCone"))

_STATS = {}


def arm(strategy, predictor):
    return f"{strategy}[{predictor}]"


class Precomputed:
    """Cone provider backed by precomputed cones, so policies do not rebuild them."""

    def __init__(self, cones_by_files):
        self._cones = cones_by_files

    def impact_cone(self, files):
        return self._cones[tuple(files)]


def cones_for(repo, horizon, name):
    """(provider, {pr: cone}, predicted overlapping pairs, mean cone size) for the suffix PRs.

    Only the two scalar statistics are cached; cones are rebuilt per cell so at
    most one predictor's cones (large for uncapped TypeScript histories) are in memory."""
    graph, warm, records = common.load_cohort(repo, horizon)
    built = predictors.build(name, graph, warm, records)
    cones = {pr.number: built.impact_cone(pr.files) for pr in records}
    del built
    key = (repo, horizon, name)
    if key not in _STATS:
        predicted = sum(not cones[a].isdisjoint(cones[b]) for a, b in combinations(sorted(cones), 2))
        _STATS[key] = (predicted, mean(len(c) for c in cones.values()))
    provider = Precomputed({tuple(pr.files): cones[pr.number] for pr in records})
    return (provider, cones, *_STATS[key])


def cfg_for(placement, rate, load):
    return common.config(placement, rate, float(load[1:]), base=WARMUP_CFG)


class PredictorSweep(common.Experiment):
    default_run = "v11_predictor_sweep"
    command = "python3 eval/v11/predictor_sweep.py"
    description = __doc__.splitlines()[0]
    compress_rows = True
    parameter_defaults = {"rates": list(common.DEFAULT_RATES), "repos": list(common.DEFAULT_REPOS)}

    def grid(self, params):
        # Interleaved so concurrent workers rarely hold the same large cohort (memory).
        return [(h, repo, seed) for seed in SEEDS for h in HORIZONS for repo in params["repos"]]

    def conditions(self, params):
        return [(p, float(r), load) for p in PLACEMENTS for r in params["rates"] for load in LOADS]

    def strategies(self):
        return [*BASELINES, *(arm(a, n) for n in predictors.names() for a in ARMS)]

    def key(self, row):
        return (row["horizon"], row["placement"], row["rate"], row["load"], row["repo"], row["seed"], row["strategy"])

    def expected_keys(self, params):
        return [(h, *c, repo, seed, s) for h, repo, seed in self.grid(params) for c in self.conditions(params)
                for s in self.strategies()]

    def cell(self, spec):
        horizon, repo, seed = spec
        if any(k[:2] != (repo, horizon) for k in common._COHORT_CACHE):
            common._COHORT_CACHE.clear()        # keep one cohort in memory per worker
        graph, warm, records = common.load_cohort(repo, horizon)
        params = self.params
        setups = []
        for placement, rate, load in self.conditions(params):
            cfg = cfg_for(placement, rate, load)
            truth = common.tree_truth(build_ground_truth(graph, records, cfg, seed))
            setups.append((dict(horizon=horizon, placement=placement, rate=rate, load=load, repo=repo, seed=seed),
                           cfg, truth))
        rows = []
        sealed = cones_for(repo, horizon, predictors.SEALED)[0]
        for base, cfg, truth in setups:
            for s in BASELINES:
                m, _ = common.simulate(graph, sealed, records, s, cfg, seed, truth=truth)
                rows.append(dict(base, strategy=s, **{k: getattr(m, k) for k in FIELDS}))
        for name in predictors.names():
            built, cones, predicted, cone_size = cones_for(repo, horizon, name)
            n = len(cones)
            for base, cfg, truth in setups:
                injected = truth.conflicting_pairs
                quality = dict(pairs_total=n * (n - 1) // 2, predicted_pairs=predicted, injected_pairs=len(injected),
                               hits=sum(not cones[a].isdisjoint(cones[b]) for a, b in injected),
                               mean_cone_size=cone_size)
                for a in ARMS:
                    m, _ = common.simulate(graph, built, records, a, cfg, seed, truth=truth)
                    rows.append(dict(base, strategy=arm(a, name), predictor=name, **quality,
                                     **{k: getattr(m, k) for k in FIELDS}))
        return {"rows": rows}

    def compute(self, params, jobs):
        self.params = params
        return super().compute(params, jobs)

    def summarize(self, rows, params):
        out = {}
        groups = {}
        for r in rows:
            groups.setdefault((r["horizon"], r["placement"], r["rate"], r["load"]), []).append(r)
        for h, p, rate, load in sorted(groups):
            suite = groups[(h, p, rate, load)]
            block = {}
            for name in predictors.names():
                qrows = [r for r in suite if r["strategy"] == arm(ARMS[0], name)]
                quality = {}
                for repo in ("pooled", *params["repos"]):
                    q = qrows if repo == "pooled" else [r for r in qrows if r["repo"] == repo]
                    inj = sum(r["injected_pairs"] for r in q)
                    hits = sum(r["hits"] for r in q)
                    pred = sum(r["predicted_pairs"] for r in q)
                    total = sum(r["pairs_total"] for r in q)
                    precision = hits / pred if pred else None
                    base_rate = inj / total
                    quality[repo] = {"recall": hits / inj if inj else None, "precision": precision,
                                     "lift_over_random": precision / base_rate if precision is not None and base_rate else None,
                                     "overlap_share": pred / total, "mean_cone_size": mean(r["mean_cone_size"] for r in q),
                                     "injected_pairs": inj, "hits": hits, "predicted_pair_cells": pred,
                                     "pair_cells": total, "seed_cells": len(q)}
                contrasts = {}
                for label, left, right in CONTRASTS:
                    sample = [dict(r, strategy="L") for r in suite if r["strategy"] == arm(left, name)]
                    sample += [dict(r, strategy="R") for r in suite if r["strategy"] == right]
                    contrasts[label] = {m: paired_contrast(sample, "L", "R", m) for m in METRICS}
                block[name] = {"quality": quality, "contrasts": contrasts}
            out[f"W={h}/{p}/{rate}/{load}"] = block
        return out

    def consistency(self, rows, params):
        sealed = {(r["repo"], r["seed"], r["horizon"], r["policy"]): r
                  for r in json.loads((ROOT / "runs/v10_warmup_expansion/metrics.json").read_text())}
        mapping = {"StackedBatch-FIFO": "StackedBatch-FIFO",
                   arm("StackedBatch-FilteredCone", predictors.SEALED): "StackedBatch-FilteredCone"}
        checked = 0
        for r in rows:
            if (r["placement"], r["rate"], r["load"]) != ("directory_proxy", 0.005, "x5") or r["strategy"] not in mapping:
                continue
            ref = sealed.get((r["repo"], r["seed"], r["horizon"], mapping[r["strategy"]]))
            if ref is None:
                continue
            if (ref["merged_prs"], ref["p95_latency_min"]) != (r["merged_prs"], r["p95_latency_min"]):
                raise ValueError(f"Disagrees with runs/v10_warmup_expansion at {r['repo']}/{r['seed']}/W={r['horizon']}")
            if "predictor" in r:
                fifo = sealed[(r["repo"], r["seed"], r["horizon"], "StackedBatch-FIFO")]
                recall = r["hits"] / r["injected_pairs"] if r["injected_pairs"] else None
                if (fifo["cone_overlap_share"], fifo["cone_recall"], fifo["cone_injected_pairs"]) != (
                        r["predicted_pairs"] / r["pairs_total"], recall, r["injected_pairs"]):
                    raise ValueError("Predictor quality disagrees with runs/v10_warmup_expansion")
            checked += 1
        return checked

    def inputs(self, params):
        return [*common.common_inputs(), Path(__file__), ROOT / "eval/v11/predictors.py",
                ROOT / "eval/warmup_expansion/harness.py", ROOT / "eval/warmup_expansion/protocol.json",
                *(common.cohort_path(r) for r in params["repos"]), ROOT / "runs/v10_warmup_expansion/metrics.json"]


if __name__ == "__main__":
    PredictorSweep().main()
