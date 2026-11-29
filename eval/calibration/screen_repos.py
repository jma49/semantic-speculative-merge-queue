"""Repository screening for the pre-registered interaction-rate calibration (run BEFORE the pre-registration commit).

Reads only activity and access metadata, never an outcome: no run conclusion, no queue-removal reason, no log text
(the probe skips jobs whose conclusion is "skipped" only because such jobs have no log).

Frame F0  every public, non-fork, non-archived repository with >= 10,000 stars (GitHub repository search,
          partitioned into star ranges so that every query returns < 1,000 results; exhaustive pagination).
Stage F1  the default branch has a GitHub-native merge queue (GraphQL Repository.mergeQueue non-null).
Stage F2  activity in the most recent complete calendar month (October 2026, UTC): merge_group Actions runs
          (REST total_count) and, when > 0, the number of distinct merge-group head SHAs (all pages of the list).
Stage F3  public logs retained at the window start: the first job that ran (not skipped) of the earliest
          merge_group run on 2026-09-01 (or the first later day with a run, up to 2026-09-07) returns HTTP 200 on
          the job-log endpoint. Only the
          status code is recorded; the log body is discarded unread.

Writes data/calibration/screening/screening.json (deterministic; the selection itself is applied by the rule in
docs/preregistration/conflict_calibration.md and is recomputed by eval/calibration/select_repos.py).
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.calibration import gh  # noqa: E402

OUT = ROOT / "data/calibration/screening/screening.json"
MONTH = "2026-10-01..2026-10-31"
LOG_DAYS = ["2026-09-0%d" % d for d in range(1, 8)]
SEARCH = """query($q:String!,$after:String){search(type:REPOSITORY,query:$q,first:100,after:$after){
 repositoryCount pageInfo{hasNextPage endCursor}
 nodes{... on Repository{nameWithOwner stargazerCount isFork isArchived isPrivate primaryLanguage{name}
  defaultBranchRef{name} mergeQueue{id url}}}}}"""
BASE = "is:public fork:false archived:false"


def count(q):
    return gh.graphql("query($q:String!){search(type:REPOSITORY,query:$q,first:1){repositoryCount}}",
                      {"q": q})["search"]["repositoryCount"]


def ranges(lo=10000, hi=None):
    """Adaptive star-range partition with < 1000 results per range."""
    out, stack = [], [(lo, hi)]
    while stack:
        a, b = stack.pop()
        q = f"{BASE} stars:{a}..{b}" if b else f"{BASE} stars:>={a}"
        n = count(q)
        if n < 1000 or (b is not None and a == b):
            out.append((a, b, n, q))
            continue
        top = b if b else 1000000
        mid = (a + top) // 2
        stack += [(a, mid), (mid + 1, b)]
    return sorted(out)


def frame():
    repos, ledger = {}, []
    for a, b, n, q in ranges():
        after, got = None, 0
        while True:
            page = gh.graphql(SEARCH, {"q": q, "after": after})["search"]
            for r in page["nodes"]:
                if r and not r["isFork"] and not r["isArchived"] and not r["isPrivate"]:
                    repos[r["nameWithOwner"]] = r
                got += 1 if r else 0
            if not page["pageInfo"]["hasNextPage"]:
                break
            after = page["pageInfo"]["endCursor"]
        ledger.append({"stars_from": a, "stars_to": b, "repository_count": n, "enumerated": got})
    return repos, ledger


def activity(repo):
    body = gh.rest(f"repos/{repo}/actions/runs", {"event": "merge_group", "created": MONTH, "per_page": 1},
                   allow_status=(403, 404, 451))
    if "_status" in body:
        return {"oct_runs": None, "status": body["_status"]}
    total = body["total_count"]
    row = {"oct_runs": total}
    if total >= 1000 and total > 30000:
        row["too_many_to_list"] = True
    if 0 < total <= 30000:
        if total < 1000:
            runs, _, _ = gh.rest_pages(f"repos/{repo}/actions/runs", {"event": "merge_group", "created": MONTH},
                                       "workflow_runs")
        else:  # the list endpoint returns at most 1000 results per query: list day by day
            runs = []
            for day in range(1, 32):
                part, t, _ = gh.rest_pages(f"repos/{repo}/actions/runs",
                                           {"event": "merge_group", "created": "2026-10-%02d" % day}, "workflow_runs")
                if t is not None and t >= 1000:
                    row["day_cap_hit"] = True
                runs.extend(part)
        row["oct_merge_groups"] = len({r["head_sha"] for r in runs})
        el = sorted((datetime.fromisoformat(r["updated_at"][:19]) - datetime.fromisoformat(
            (r.get("run_started_at") or r["created_at"])[:19])).total_seconds() / 60 for r in runs)
        row["oct_median_run_minutes"] = round((el[(len(el) - 1) // 2] + el[len(el) // 2]) / 2, 2) if el else None
        row["oct_runs_listed"] = len(runs)
        row["oct_workflows"] = len({r["workflow_id"] for r in runs})
    return row


def logs_public(repo):
    for day in LOG_DAYS:
        runs = gh.rest(f"repos/{repo}/actions/runs", {"event": "merge_group", "created": day, "per_page": 100})
        if not runs.get("workflow_runs"):
            continue
        first = min(runs["workflow_runs"], key=lambda r: (r["created_at"], r["id"]))
        jobs = gh.rest(f"repos/{repo}/actions/runs/{first['id']}/jobs", {"per_page": 100, "filter": "all"})
        ran = [j for j in jobs.get("jobs", []) if j.get("conclusion") not in ("skipped", None) and j.get("steps")]
        if not ran:
            continue
        _, status, _ = gh.job_log(repo, min(ran, key=lambda j: j["id"])["id"])
        return {"log_probe_day": day, "log_probe_run": first["id"], "log_probe_status": status}
    return {"log_probe_day": None, "log_probe_status": None}


def main():
    started = datetime.now(timezone.utc).isoformat()
    repos, ledger = frame()
    mq = sorted(n for n, r in repos.items() if r["mergeQueue"])
    def screen(name):
        r = repos[name]
        row = {"repo": name, "stars": r["stargazerCount"], "language": (r["primaryLanguage"] or {}).get("name"),
               "default_branch": (r["defaultBranchRef"] or {}).get("name"), "merge_queue_url": r["mergeQueue"]["url"]}
        row.update(activity(name))
        if row.get("oct_merge_groups"):
            row.update(logs_public(name))
        print(row, flush=True)
        return row

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(screen, mq))
    out = {"screened_at_start_utc": started, "screened_at_end_utc": datetime.now(timezone.utc).isoformat(),
           "frame_query": BASE + " stars:>=10000", "frame_partition": ledger, "frame_size": len(repos),
           "merge_queue_repositories": rows, "api_calls": dict(gh.STATS),
           "reads": "activity and access metadata only: stars, language, merge-queue presence, merge_group run "
                    "counts and head SHAs for October 2026, HTTP status of one September job-log probe"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    import json
    OUT.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("frame", len(repos), "with merge queue", len(mq), gh.STATS)


if __name__ == "__main__":
    main()
