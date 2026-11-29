"""EXPLORATORY (not a sealed run): revert and fix-forward signals on the trace repositories' main branches,
plus push-to-main GitHub Actions outcomes.

Writes data/conflict_calibration_explore/reverts.json.gz. Uses the GitHub search API (30 req/min) via gh.
Cost (measured): ~2 search requests per (repo, query) + 1 REST page per 100 push runs; < 60 requests total.
"""
from __future__ import annotations

import gzip
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
# Windows = the merged-at span of the cohorts already in data/ (warm-up cohort start .. trace end),
# except TypeScript/Cargo which use the 30-day queue window of data/queue30.
WINDOWS = {
    "kubernetes/kubernetes": ("2026-09-26", "2026-11-26", "master"),
    "vercel/next.js": ("2026-09-25", "2026-11-26", "canary"),
    "microsoft/TypeScript": ("2026-10-28", "2026-11-26", "main"),
    "rust-lang/cargo": ("2026-10-28", "2026-11-26", "master"),
}
QUERIES = {
    "revert": 'Revert in:title',
    "fix_build": '"fix build" in:title',
    "fix_test": '"fix test" in:title',
    "fix_ci": '"fix ci" in:title',
    "broken": 'broken in:title',
    "unbreak": 'unbreak in:title',
}


def gh(*args):
    out = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(out.stderr[:400])
    return json.loads(out.stdout)


def search(q):
    items, page = [], 1
    while True:
        body = gh("-X", "GET", "search/issues", "-f", f"q={q}", "-f", "per_page=100", "-f", f"page={page}")
        items += [{k: it.get(k) for k in ("number", "title", "body", "created_at", "closed_at", "html_url")}
                  | {"merged_at": (it.get("pull_request") or {}).get("merged_at")} for it in body["items"]]
        time.sleep(2.5)
        if len(items) >= body["total_count"] or not body["items"] or page >= 10:
            return {"total_count": body["total_count"], "items": items}
        page += 1


def main():
    out = {"exploratory": True, "windows": WINDOWS, "queries": QUERIES, "repos": {}}
    for repo, (lo, hi, branch) in WINDOWS.items():
        base = f"repo:{repo} is:pr is:merged merged:{lo}..{hi}"
        res = {"all_merged": search(base + " created:>2000-01-01")["total_count"]}
        for key, q in QUERIES.items():
            res[key] = search(f"{base} {q}")
        runs, page = [], 1
        while True:
            body = gh(f"repos/{repo}/actions/runs?event=push&branch={branch}&created={lo}..{hi}&per_page=100&page={page}")
            runs += [{k: r.get(k) for k in ("id", "name", "conclusion", "head_sha", "created_at", "run_attempt")}
                     for r in body["workflow_runs"]]
            if len(runs) >= body["total_count"] or not body["workflow_runs"] or page >= 20:
                break
            page += 1
        res["push_runs"] = {"total_count": body["total_count"], "runs": runs}
        out["repos"][repo] = res
        print(repo, res["all_merged"], res["revert"]["total_count"], {k: res[k]["total_count"] for k in QUERIES},
              len(runs), flush=True)
    (OUT / "reverts.json.gz").write_bytes(gzip.compress(json.dumps(out, sort_keys=True).encode(), mtime=0))


if __name__ == "__main__":
    main()
