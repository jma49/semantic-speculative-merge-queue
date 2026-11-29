"""Render sealed Phase 2 summaries (warm-up sweep + 30-day queue audit) as Markdown."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
METRICS = [("merged_prs", "Accepted", 1, "{:+.2f}"),
           ("false_rejection_rate", "Clean FRR (pp)", 100, "{:+.2f}"),
           ("p95_latency_min", "Survivor P95 (min)", 1, "{:+.1f}"),
           ("ci_minutes_per_merged_pr", "CI-min/merge", 1, "{:+.1f}"),
           ("stale_rechecks", "Stale rechecks", 1, "{:+.1f}"),
           ("canceled_ci_minutes", "Canceled CI-min", 1, "{:+.0f}")]
REPOS = ("pooled", "kubernetes", "typescript", "nextjs")


def fmt(c, scale, pattern):
    lo, hi = (scale * x for x in c["ci95"])
    return f"{pattern.format(scale * c['difference'])} [{pattern.format(lo)}, {pattern.format(hi)}]"


def render(warm, queue):
    out = ["# Phase 2 evidence: warm-up horizon sweep and 30-day native queue audit", "",
           "Sources: runs/v10_warmup_expansion/summary.json, runs/queue30/summary.json. "
           "Fixed last 250 merged PRs per repository; warm-up = W PRs immediately preceding. "
           "Intervals: 95% paired seed-block bootstrap over 20 seeds (pooled cells average three repositories per seed).", ""]
    for title, key in (("StackedBatch-FilteredCone minus StackedBatch-FIFO", "filtered_minus_fifo"),
                       ("StackedBatch-FilteredCone at W minus at W=50", "filtered_minus_filtered_at_50")):
        out += [f"## {title}", ""]
        for label_key, label, scale, pat in METRICS:
            horizons = sorted(warm["pooled"][key], key=int)
            out += [f"### {label}", "", "| W | " + " | ".join(REPOS) + " |", "|---|" + "---|" * len(REPOS)]
            for h in horizons:
                out.append(f"| {h} | " + " | ".join(fmt(warm[r][key][h][label_key], scale, pat) for r in REPOS) + " |")
            out.append("")
    out += ["## Filtered-cone density and recall on the evaluation suffix", "",
            "| W | " + " | ".join(f"{r} overlap / recall" for r in REPOS[1:]) + " |", "|---|" + "---|" * 3]
    for h in sorted(warm["pooled"]["cone"], key=int):
        cells = []
        for r in REPOS[1:]:
            c = warm[r]["cone"][h]
            rec = "n/a" if c["mean_recall"] is None else f"{100 * c['mean_recall']:.1f}%"
            cells.append(f"{100 * c['overlap_share']:.1f}% / {rec} ({c['mean_injected_pairs']:.1f} pairs)")
        out.append(f"| {h} | " + " | ".join(cells) + " |")
    out += ["", "## 30-day native merge-queue audit (2026-10-28 to 2026-11-26 UTC)", "",
            "| Repository | Eligible PRs | Admissions | Distinct PRs | Re-admitted PRs | Removals (reasons) | merge_group runs | Branch PRs without admission |",
            "|---|---|---|---|---|---|---|---|"]
    for repo, q in queue.items():
        reasons = ", ".join(f"{k} {v}" for k, v in q["removal_reasons"].items())
        out.append(f"| {repo} | {q['eligible_prs']} | {q['admissions']} | {q['distinct_admitted_prs']} | "
                   f"{q['readmitted_prs']} ({q['readmission_events']} events) | {q['removals']} ({reasons}) | "
                   f"{q['workflow_runs']} | {len(q['branch_prs_missing_admission'])} |")
    out += ["", "| Repository / workflow | Runs (conclusions) | Missing durations | Re-run attempts | Success elapsed P50 / P90 / P95 / P99 / max (min) | >12 / >16 / >20 min | Outside 12+/-4 |",
            "|---|---|---|---|---|---|---|"]
    for repo, q in queue.items():
        for name, w in q["by_workflow"].items():
            e = w["elapsed_min_success"]
            concl = ", ".join(f"{k} {v}" for k, v in sorted(w["conclusions"].items()))
            if e["n"]:
                dist = " / ".join(f"{e[k]:.1f}" for k in ("p50", "p90", "p95", "p99", "max"))
                share = " / ".join(f"{100 * e[f'share_above_{t}']:.0f}%" for t in (12, 16, 20))
                out_of = f"{100 * e['share_outside_frozen_12pm4']:.0f}%"
            else:
                dist = share = out_of = "n/a"
            out.append(f"| {repo} / {name} | {w['runs']} ({concl}) | {w['missing_duration']} | "
                       f"{w['retried_attempts']} | {dist} | {share} | {out_of} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    text = render(json.loads((ROOT / "runs/v10_warmup_expansion/summary.json").read_text()),
                  json.loads((ROOT / "runs/queue30/summary.json").read_text()))
    target = ROOT / "reports/v10_phase2.md"
    if "--check" in sys.argv:
        if target.read_text() != text:
            raise SystemExit("reports/v10_phase2.md is stale")
    else:
        target.write_text(text)
