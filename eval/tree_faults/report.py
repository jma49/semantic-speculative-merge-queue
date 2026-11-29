"""Render the sealed v10 summary as a Markdown evidence table (no new numbers)."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs/v10_tree_controlled"
METRICS = [("merged_prs", "Accepted", 1, "{:+.2f}"),
           ("false_rejection_rate", "Clean FRR (pp)", 100, "{:+.2f}"),
           ("p95_latency_min", "Survivor P95 (min)", 1, "{:+.1f}"),
           ("ci_minutes_per_merged_pr", "CI-min/merge", 1, "{:+.1f}"),
           ("stale_rechecks", "Stale rechecks", 1, "{:+.1f}"),
           ("canceled_ci_minutes", "Canceled CI-min", 1, "{:+.0f}")]
REPOS = ("kubernetes", "typescript", "nextjs")


def fmt(c, scale, pattern):
    lo, hi = (scale * x for x in c["ci95"])
    return f"{pattern.format(scale * c['difference'])} [{pattern.format(lo)}, {pattern.format(hi)}] p={c['sign_test_p']:.3g}"


def render(summary):
    out = ["# v10 candidate-tree controlled experiment (Phase 1)", "",
           "Source: runs/v10_tree_controlled/summary.json. Pooled cell = mean of 60 paired runs "
           "(20 seeds x 3 repositories); interval = 95% paired seed-block bootstrap; p = exact two-sided sign test "
           "over seed blocks. Per-repository cells use 20 seeds.", ""]
    for cond, block in summary.items():
        out += [f"## {cond}", ""]
        for name in block["pooled"]["contrasts"]:
            out += [f"### {name}", "", "| Metric | Pooled | " + " | ".join(REPOS) + " |",
                    "|---|---|" + "---|" * len(REPOS)]
            for key, label, scale, pat in METRICS:
                cells = [fmt(block[r]["contrasts"][name][key], scale, pat) for r in ("pooled", *REPOS)]
                out.append(f"| {label} | " + " | ".join(cells) + " |")
            out.append("")
        out += ["### Means (pooled)", "", "| Strategy | " + " | ".join(m[1] for m in METRICS) + " |",
                "|---|" + "---|" * len(METRICS)]
        for strat, vals in block["pooled"]["means"].items():
            out.append(f"| {strat} | " + " | ".join(f"{s * vals[k]:.2f}" for k, _, s, _ in METRICS) + " |")
        out.append("")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    text = render(json.loads((RUN / "summary.json").read_text()))
    target = ROOT / "reports/v10_phase1.md"
    if "--check" in sys.argv:
        if target.read_text() != text:
            raise SystemExit("reports/v10_phase1.md is stale")
    else:
        target.write_text(text)
