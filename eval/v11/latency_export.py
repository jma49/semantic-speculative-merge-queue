"""Per-PR latency export for the primary candidate-tree contrasts (review change 12, figure F-3).

For every cell (condition x repository x seed) and each of the eight policies
in the primary contrasts, the run stores each PR's time from arrival to
resolution (integer seconds) and its outcome (m merged, d rejected defective,
p rejected persistent conflict, f false rejection) in latencies.jsonl.gz, one
JSON line per cell with PRs in ascending number. metrics.json holds exact
per-cell quantiles of merged-PR latency; summary.json holds pooled quantiles,
a coarse pooled ECDF, and paired seed-block contrasts of per-cell quantiles.

Grid: synthetic 12 +/- 2 minute jobs at placements {parametric,
directory_proxy, uniform} x pair rates (--rates; default 0.005, 0.001, 0.0003)
x loads {trace, x1, x5, x15}, plus the dense 0.18 stress row at x5; and
Cargo-like jobs (moments from runs/queue30, as in runs/v10_load_sweep) at the
parametric placement, rate 0.005, the same four loads. Cells shared with
runs/v10_tree_controlled or runs/v10_load_sweep must reproduce their merged
count and P95 exactly.
"""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from eval.baselines_v8.export_v8_baselines import paired_contrast  # noqa: E402
from eval.load_sweep.harness import durations  # noqa: E402
from eval.v11 import common  # noqa: E402
from eval.v11.common import ROOT, SEEDS, mean  # noqa: E402
from ssmq.simulator import _percentile  # noqa: E402

POLICIES = ("SSMQ-FilteredCone", "FIFOBatchRetry", "FilteredCone-NoOverlapPromotion", "SSMQ-NoCone",
            "StackedBatch-FilteredCone", "StackedBatch-FIFO", "StackedSingle-FilteredCone", "StackedSingle-FIFO")
CONTRASTS = [("SSMQ-FilteredCone", "FIFOBatchRetry"), ("SSMQ-FilteredCone", "FilteredCone-NoOverlapPromotion"),
             ("SSMQ-FilteredCone", "SSMQ-NoCone"), ("StackedBatch-FilteredCone", "StackedBatch-FIFO"),
             ("StackedSingle-FilteredCone", "StackedSingle-FIFO")]
LOADS = ("trace", "x1", "x5", "x15")
QUANTILES = (("p10", .10), ("p25", .25), ("p50", .50), ("p75", .75), ("p90", .90), ("p95", .95), ("p99", .99))
ECDF_GRID_MIN = (5, 15, 30, 60, 120, 240, 480, 960, 1920)
CODES = {"defective": "d", "persistent_conflict": "p", "false": "f"}


def conditions(params):
    out = [("synthetic", p, float(r), load) for p in common.PLACEMENTS for r in params["rates"] for load in LOADS]
    out.append(("synthetic", "parametric", 0.18, "x5"))
    out += [("cargo_observed", "parametric", 0.005, load) for load in LOADS]
    return out


def label(c):
    return "/".join(map(str, c))


class LatencyExport(common.Experiment):
    default_run = "v11_latency_export"
    command = "python3 eval/v11/latency_export.py"
    description = __doc__.splitlines()[0]
    compress_rows = True
    parameter_defaults = {"rates": list(common.DEFAULT_RATES), "repos": list(common.DEFAULT_REPOS)}

    def grid(self, params):
        return [(c, repo, seed) for c in conditions(params) for repo in params["repos"] for seed in SEEDS]

    def key(self, row):
        return (row["profile"], row["placement"], row["rate"], row["load"], row["repo"], row["seed"], row["strategy"])

    def expected_keys(self, params):
        return [(*c, repo, seed, s) for c, repo, seed in self.grid(params) for s in POLICIES]

    def cell(self, spec):
        (profile, placement, rate, load), repo, seed = spec
        g, fg, records = common.load_trace_repo(repo)
        mean_d, std_d = durations()[profile]
        velocity = common.load_multiplier(load, repo)
        cfg = common.config(placement, rate, velocity, ci_duration_min=mean_d, ci_duration_std=std_d)
        numbers = sorted(pr.number for pr in records)
        line = {"profile": profile, "placement": placement, "rate": rate, "load": load, "repo": repo,
                "seed": seed, "prs": numbers, "policies": {}}
        rows = []
        for s in POLICIES:
            m, sim = common.simulate(g, fg, records, s, cfg, seed)
            resolved, outcome = dict(sim.merged), {n: "m" for n in sim.merged}
            for when, number, cause in sim.reject_log:
                resolved[number], outcome[number] = when, CODES[cause]
            latencies = sorted(t - sim.arrivals[n] for n, t in sim.merged.items())
            if _percentile(latencies, .95) != m.p95_latency_min:
                raise RuntimeError("latency export disagrees with engine P95")
            line["policies"][s] = {"t_s": [int(round(60.0 * (resolved[n] - sim.arrivals[n]))) for n in numbers],
                                   "outcome": "".join(outcome[n] for n in numbers)}
            row = dict(profile=profile, placement=placement, rate=rate, load=load, repo=repo, seed=seed,
                       strategy=s, merged_prs=m.merged_prs, rejected_prs=m.rejected_prs,
                       offered_prs_per_hr=velocity * common.BASELINE_ARRIVALS_PER_HR,
                       mean_latency_min=mean(latencies), max_latency_min=latencies[-1])
            row.update({f"{q}_latency_min": _percentile(latencies, v) for q, v in QUANTILES})
            rows.append(row)
        return {"rows": rows, "extra": [line]}

    @staticmethod
    def lines_bytes(extra):
        extra = sorted(extra, key=lambda x: (x["profile"], x["placement"], x["rate"], x["load"], x["repo"], x["seed"]))
        return common.compact(extra)

    def extra_outputs(self, extra, params):
        raw = self.lines_bytes(extra)
        from hashlib import sha256
        return ({"latencies.jsonl.gz": common.gz(raw)},
                {"uncompressed_sha256": {"latencies.jsonl.gz": sha256(raw).hexdigest()},
                 "latency_format": "per cell: prs (ascending numbers) and, per policy, t_s (arrival to resolution, "
                                   "integer seconds) and outcome (m merged, d defective, p persistent conflict, "
                                   "f false rejection), aligned with prs"})

    def verify_extra(self, run_dir, rows, manifest, resimulated_extra=None):
        from hashlib import sha256
        raw = common.gunzip(Path(run_dir) / "latencies.jsonl.gz")
        if sha256(raw).hexdigest() != manifest["uncompressed_sha256"]["latencies.jsonl.gz"]:
            raise ValueError("latency file content hash mismatch")
        if resimulated_extra is not None:
            if self.lines_bytes(resimulated_extra) != raw:
                raise ValueError("re-simulated latencies differ")
            return "latencies identical"
        index = {self.key(r): r for r in rows}
        checked = 0
        for text in raw.decode().splitlines():
            cell = json.loads(text)
            for s, data in cell["policies"].items():
                row = index[(cell["profile"], cell["placement"], cell["rate"], cell["load"], cell["repo"], cell["seed"], s)]
                merged = sorted(t / 60.0 for t, o in zip(data["t_s"], data["outcome"]) if o == "m")
                if len(merged) != row["merged_prs"] or len(data["outcome"]) != row["merged_prs"] + row["rejected_prs"]:
                    raise ValueError("latency file counts disagree with metrics")
                for q, v in QUANTILES:
                    if abs(_percentile(merged, v) - row[f"{q}_latency_min"]) > 1 / 120 + 1e-9:
                        raise ValueError(f"latency file {q} disagrees with metrics beyond rounding")
                checked += 1
        return f"{checked} per-PR latency vectors match exact quantiles within rounding"

    def summarize(self, rows, params):
        out = {}
        raw_rows = rows
        for c in conditions(params):
            suite = [r for r in raw_rows if (r["profile"], r["placement"], r["rate"], r["load"]) == c]
            block = {"means": {s: {k: mean(r[k] for r in suite if r["strategy"] == s)
                                   for k in ("merged_prs", "mean_latency_min", *(f"{q}_latency_min" for q, _ in QUANTILES))}
                               for s in POLICIES},
                     "contrasts": {f"{a} minus {b}": {f"{q}_latency_min": paired_contrast(suite, a, b, f"{q}_latency_min")
                                                      for q in ("p50", "p75", "p90", "p95", "p99")}
                                   for a, b in CONTRASTS}}
            out[label(c)] = block
        return out

    def consistency(self, rows, params):
        tree = {(r["condition"], r["repo"], r["seed"], r["strategy"]): r
                for r in json.loads((ROOT / "runs/v10_tree_controlled/metrics.json").read_text())}
        sweep = {(r["profile"], r["load"], r["repo"], r["seed"], r["strategy"]): r
                 for r in json.loads((ROOT / "runs/v10_load_sweep/metrics.json").read_text())}
        tree_map = {("synthetic", "parametric", 0.005, "x5"): "nominal",
                    ("synthetic", "parametric", 0.005, "x15"): "saturated",
                    ("synthetic", "directory_proxy", 0.005, "x5"): "directory_proxy",
                    ("synthetic", "uniform", 0.005, "x5"): "uniform_null",
                    ("synthetic", "parametric", 0.18, "x5"): "dense_stress"}
        checked = 0
        for r in rows:
            c = (r["profile"], r["placement"], r["rate"], r["load"])
            refs = []
            if c in tree_map:
                refs.append(tree[(tree_map[c], r["repo"], r["seed"], r["strategy"])])
            if c[1:3] == ("parametric", 0.005):
                refs.append(sweep[(r["profile"], r["load"], r["repo"], r["seed"], r["strategy"])])
            for ref in refs:
                if (ref["merged_prs"], ref["p95_latency_min"]) != (r["merged_prs"], r["p95_latency_min"]):
                    raise ValueError(f"Disagrees with sealed run at {label(c)}/{r['repo']}/{r['seed']}/{r['strategy']}")
                checked += 1
        return checked

    def inputs(self, params):
        return [*common.common_inputs(), Path(__file__), ROOT / "eval/load_sweep/harness.py",
                ROOT / "eval/load_sweep/protocol.json", ROOT / "runs/queue30/summary.json",
                *(common.trace_path(r) for r in params["repos"]),
                ROOT / "runs/v10_tree_controlled/metrics.json", ROOT / "runs/v10_load_sweep/metrics.json"]


if __name__ == "__main__":
    LatencyExport().main()
