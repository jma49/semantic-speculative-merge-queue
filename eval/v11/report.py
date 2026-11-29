"""Render reports/generalization_v11_tables.md from the sealed v11 summaries (--check: verify it is current).

Every number in the tables is read from a sealed summary.json; nothing is typed by hand.
Intervals: 95% paired seed-block percentile bootstrap (20 seed blocks, each the
mean of the repositories); p: exact two-sided sign test over the 20 blocks.
"""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports/generalization_v11_tables.md"
RUNS = {"matched": "v11_matched_arms", "capacity": "v11_capacity_bound", "latency": "v11_latency_export",
        "predictor": "v11_predictor_sweep", "bugsjs": "v11_bugsjs_express"}


def load(key):
    path = ROOT / "runs" / RUNS[key]
    return json.loads((path / "summary.json").read_text()), json.loads((path / "manifest.json").read_text())


def ci(c, digits=1, p=True):
    lo, hi = c["ci95"]
    text = f"{c['difference']:+.{digits}f} [{lo:+.{digits}f}, {hi:+.{digits}f}]"
    return text + (f" p={c['sign_test_p']:.3g}" if p else "")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def matched():
    s, m = load("matched")
    rows = []
    for label, b in s.items():
        c = b["contrasts"]
        ch = b["cells_with_changed_trajectory"]
        rows.append([label, ci(c["unmatched: FilteredCone minus NoCone"]["p95_latency_min"]),
                     ci(c["matched on unfiltered gate/ranker inputs"]["p95_latency_min"]),
                     ci(c["matched on filtered gate/ranker inputs"]["p95_latency_min"]),
                     ci(c["change from matching (unfiltered inputs)"]["p95_latency_min"], p=False),
                     ci(c["unmatched: FilteredCone minus NoCone"]["merged_prs"], 2, False),
                     ci(c["matched on unfiltered gate/ranker inputs"]["merged_prs"], 2, False),
                     "/".join(str(v["changed"]) for v in ch.values()) + f" of {next(iter(ch.values()))['cells']}"])
    return (f"## 2. Matched arms ({m['run_id']}, {m['record_count']} cells)\n\n"
            "Condition = placement/pair rate/load. dP95 in minutes, dAcc = accepted PRs (of 150). "
            "Changed = cells whose trajectory differs after matching (FilteredCone|gate=unfiltered vs FilteredCone / "
            "NoCone|gate=filtered vs NoCone).\n\n"
            + table(["condition", "unmatched dP95", "matched (unfiltered inputs) dP95", "matched (filtered inputs) dP95",
                     "matching effect dP95", "unmatched dAcc", "matched dAcc", "changed cells"], rows))


def capacity():
    s, m = load("capacity")
    out = [f"## 3. Capacity bound ({m['run_id']}, {m['record_count']} cells; burst load x100)\n"]
    default = "d=12,sigma=2,K=8,W=8,D=4"
    regimes = list(s["grid"][default])
    rows = []
    for strat, v in s["grid"][default][regimes[0]].items():
        row = [strat, v["bound"]["family"], f"{v['bound']['nominal']:.1f}", f"{v['bound']['strict']:.1f}",
               f"{v['mean_commit_width']:.2f}", f"{v['bound']['width_adjusted']:.1f}"]
        for r in regimes:
            sr = s["grid"][default][r][strat]["service_rate"]
            row.append(f"{sr['mean']:.1f} [{sr['ci95'][0]:.1f}, {sr['ci95'][1]:.1f}] ({s['grid'][default][r][strat]['ratio_to_nominal']:.2f})")
        rows.append(row)
    out.append(f"Default shape {default}. Service rate = PRs merged per hour between first and last commit "
               "(mean over 20 seed blocks [95% CI]; ratio to the nominal bound in parentheses). Width = mean "
               "committed width in the fault-free regime.\n\n")
    out.append(table(["policy", "family", "bound nominal", "bound strict", "width (fault-free)",
                      "width-adjusted bound", *(f"service {r}" for r in regimes)], rows))
    for title, keys in (("Duration x batch cap (W=8, D=4)", [k for k in s["grid"] if k.endswith("W=8,D=4")]),
                        ("Workers x depth (d=12, K=8)", [k for k in s["grid"] if k.startswith("d=12,sigma=2,K=8,")])):
        rows = []
        for k in keys:
            for strat in ("FIFOBatchRetry", "SSMQ-FilteredCone", "Bors-BatchBisect", "StackedBatch-FIFO",
                          "StackedSingle-FIFO", "FIFOOutcomeTree"):
                if strat not in s["grid"][k]["fault_free"]:
                    continue
                ff = s["grid"][k]["fault_free"][strat]
                worst = max(s["grid"][k][r][strat]["max_cell_ratio_to_strict"] for r in regimes)
                rows.append([k, strat, f"{ff['bound']['nominal']:.1f}", f"{ff['bound']['strict']:.1f}",
                             f"{ff['service_rate']['mean']:.1f}", f"{ff['ratio_to_nominal']:.2f}",
                             f"{ff['ratio_to_width_adjusted']:.2f}",
                             *(f"{s['grid'][k][r][strat]['service_rate']['mean']:.1f}" for r in regimes[1:]),
                             f"{worst:.2f}"])
        out.append(f"\n### {title}\n\n" + table(["shape", "policy", "nominal", "strict", "service (fault-free)",
                                                  "ratio nominal", "ratio width-adj.",
                                                  *(f"service {r}" for r in regimes[1:]), "max cell / strict"], rows))
    rows = []
    for profile, block in s["load_sweep_check"].items():
        for strat, v in block.items():
            top = v["series"][-1]
            rows.append([profile, strat, f"{v['bound']['nominal']:.1f}", f"{top['offered_prs_per_hr']:.0f}",
                         f"{top['throughput_prs_per_hr']:.2f}", f"{v['max_load_throughput_over_nominal_bound']:.2f}",
                         v["first_load_falling_behind"] or "never"])
    out.append("\n### Sealed load sweep (runs/v10_load_sweep) against the bound (K=8, W=8, D=4)\n\n"
               "Throughput there is merged PRs / makespan (arrival span included). 'Falls behind' = first load "
               "whose throughput is below 0.9 x the accepted-PR arrival rate.\n\n"
               + table(["profile", "policy", "nominal bound", "max offered", "throughput at max load",
                        "throughput / bound", "falls behind from"], rows))
    return "".join(out)


def latency():
    s, m = load("latency")
    rows = []
    for label, b in s.items():
        for name, c in b["contrasts"].items():
            rows.append([label, name.replace(" minus ", " - "),
                         *(ci(c[f"{q}_latency_min"], 1, False) for q in ("p50", "p90", "p95", "p99"))])
    return (f"## 4. Per-PR latency export ({m['run_id']}, {m['record_count']} cells)\n\n"
            "Condition = duration profile/placement/pair rate/load. Paired differences of per-cell latency "
            "quantiles of merged PRs (minutes). Per-PR vectors: runs/v11_latency_export/latencies.jsonl.gz.\n\n"
            + table(["condition", "contrast", "dP50", "dP90", "dP95", "dP99"], rows))


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(x, y):
    from math import fsum, sqrt
    rx, ry = ranks(x), ranks(y)
    mx, my = fsum(rx) / len(rx), fsum(ry) / len(ry)
    num = fsum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = sqrt(fsum((a - mx) ** 2 for a in rx) * fsum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def predictor_overview(s):
    rows = []
    for label, block in s.items():
        names = list(block)
        q = [block[n]["quality"]["pooled"] for n in names]
        stk = [block[n]["contrasts"]["stacked"]["p95_latency_min"]["difference"] for n in names]
        acc = [block[n]["contrasts"]["stacked"]["merged_prs"]["difference"] for n in names]
        uns = [block[n]["contrasts"]["unstacked_vs_fifo"]["p95_latency_min"] for n in names]
        unc = [block[n]["contrasts"]["unstacked_vs_nocone"]["p95_latency_min"] for n in names]
        lift = [x["lift_over_random"] for x in q]
        share = [x["overlap_share"] for x in q]
        best = min(range(len(names)), key=lambda i: stk[i])
        sealed = names.index("cochange_m20_s1")
        rows.append([label, f"{spearman(share, stk):+.2f}",
                     "n/a" if None in lift else f"{spearman(lift, stk):+.2f}",
                     f"{min(lift):.2f}-{max(lift):.2f}" if None not in lift else "n/a",
                     f"{names[best]} {stk[best]:+.1f} (dAcc {acc[best]:+.2f})",
                     f"{stk[sealed]:+.1f} (dAcc {acc[sealed]:+.2f})",
                     f"{sum(c['ci95'][0] > 0 for c in stk_ci(block, 'stacked'))}/{len(names)} worse, "
                     f"{sum(c['ci95'][1] < 0 for c in stk_ci(block, 'stacked'))}/{len(names)} better",
                     f"{sum(c['ci95'][1] < 0 for c in uns)}/{len(names)}",
                     f"{min(c['difference'] for c in unc):+.1f} to {max(c['difference'] for c in unc):+.1f}"])
    return table(["block", "rho(overlap share, stacked dP95)", "rho(lift, stacked dP95)", "lift range",
                  "largest stacked P95 gain", "sealed predictor (m20 s1)", "stacked dP95 interval",
                  "unstacked vs FIFO better", "unstacked vs NoCone dP95 range"], rows)


def stk_ci(block, key):
    return [block[n]["contrasts"][key]["p95_latency_min"] for n in block]


def predictor():
    s, m = load("predictor")
    out = [f"## 1. Predictor sweep ({m['run_id']}, {m['record_count']} cells)\n\n"
           "Pooled over 3 repositories x 20 seeds. Recall/precision against injected pairs (hits / injected, "
           "hits / predicted pair-cells); lift = precision / base rate. dP95 in minutes, dAcc in PRs.\n\n"
           "### Overview across the 22 predictors (Spearman rank correlations over predictors; interval counts are "
           "predictors whose 95% interval excludes zero)\n\n" + predictor_overview(s)]
    for label, block in s.items():
        rows = []
        for name, v in block.items():
            q = v["quality"]["pooled"]
            c = v["contrasts"]
            fmt = lambda x, d=3: "n/a" if x is None else f"{x:.{d}f}"
            rows.append([name, f"{q['overlap_share']:.3f}", f"{q['mean_cone_size']:.0f}",
                         f"{fmt(q['recall'])} ({q['hits']}/{q['injected_pairs']})", fmt(q["precision"], 4),
                         fmt(q["lift_over_random"], 2),
                         ci(c["stacked"]["p95_latency_min"]), ci(c["stacked"]["merged_prs"], 2, False),
                         ci(c["unstacked_vs_fifo"]["p95_latency_min"]), ci(c["unstacked_vs_nocone"]["p95_latency_min"])])
        out.append(f"\n### {label}\n\n" + table(
            ["predictor", "overlap share", "mean cone", "recall (hits/injected)", "precision", "lift",
             "stacked dP95 vs FIFO", "stacked dAcc", "unstacked dP95 vs FIFO", "unstacked dP95 vs NoCone"], rows))
    return "".join(out)


def bugsjs():
    s, m = load("bugsjs")
    out = [f"## 5. BugsJS express ({m['run_id']}, {m['record_count']} cases, Node {s['node_version']})\n\n",
           "Bug status: " + ", ".join(f"{k}: {v}" for k, v in sorted(s["status_counts"].items())) + "\n\n"]
    rows = []
    for kind, b in s["regimes"].items():
        for signal in ("full", "absent"):
            a, f = b[f"{signal}_ast"], b[f"{signal}_file"]
            t = b[f"{signal}_ast_vs_file"]
            rows.append([kind, signal, f"{b['cases']} ({b['bugs']} bugs)", f"{a['top1_fault']}/{b['cases']}",
                         f"{f['top1_fault']}/{b['cases']}", f"{a['top_tied']} / {f['top_tied']}",
                         f"{a['bugs_correct_under_both_polarities']} / {f['bugs_correct_under_both_polarities']}",
                         f"{t['ast_only']}:{t['file_only']} p={t['sign_test_p']:.3g}",
                         f"{a['complement_pass']} / {f['complement_pass']}"])
    out.append(table(["regime", "signal", "cases", "AST top-1 fault", "file top-1 fault", "top tied (AST / file)",
                      "bugs right in both polarities (AST / file)", "discordant AST:file, sign p",
                      "complement passes (AST / file)"], rows))
    skipped = {k: b["skipped_bugs"] for k, b in s["regimes"].items() if b["skipped_bugs"]}
    if skipped:
        out.append("\nRegimes not built: " + "; ".join(f"{k}: " + ", ".join(f"{bug} ({why})" for bug, why in v.items())
                                                       for k, v in skipped.items()) + "\n")
    return "".join(out)


def render():
    parts = ["# Generalization and robustness experiments: generated tables\n\n",
             "Generated by `python3 eval/v11/report.py` from the sealed summaries; see "
             "reports/generalization_v11.md for the interpretation.\n\n"]
    for fn in (predictor, matched, capacity, latency, bugsjs):
        parts.append(fn() + "\n")
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = render()
    if args.check:
        if OUT.read_text() != text:
            sys.exit("reports/generalization_v11_tables.md is stale; run python3 eval/v11/report.py")
        print("Generated v11 tables are current.")
        return
    OUT.write_text(text)


if __name__ == "__main__":
    main()
