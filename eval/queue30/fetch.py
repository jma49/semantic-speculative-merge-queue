"""Fetch every accessible PR eligible for a queue event, plus all workflow records."""
from __future__ import annotations

import gzip
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.queue_events_v8._github_graphql import graphql
from eval.historical_ci._github_http import request_json
import os

SPEC = json.loads((Path(__file__).with_name("protocol.json")).read_text())
DATA = ROOT / "data/queue30"
START, END = SPEC["start_inclusive"], SPEC["end_exclusive"]
PR_FIELDS = "id number createdAt closedAt updatedAt state"
PAGE = "pageInfo{endCursor hasNextPage}"
EVENT_FIELDS = """__typename ... on AddedToMergeQueueEvent{id createdAt}
                  ... on RemovedFromMergeQueueEvent{id createdAt reason}"""
EVENT_TYPES = "[ADDED_TO_MERGE_QUEUE_EVENT, REMOVED_FROM_MERGE_QUEUE_EVENT]"


def api(query, **variables):
    return graphql(query, variables)[0]


def candidates(repo):
    owner, name = repo.split("/")
    eligible = {}
    ledger = []
    for cohort, selector in [
        ("open", "states:OPEN,orderBy:{field:CREATED_AT,direction:DESC}"),
        ("recent", "orderBy:{field:UPDATED_AT,direction:DESC}"),
    ]:
        query = f"""query($owner:String!,$name:String!,$after:String){{
        repository(owner:$owner,name:$name){{pullRequests(first:100,after:$after,{selector}){{
        nodes{{{PR_FIELDS}}} {PAGE} }} }} }}"""
        cursor = None
        while True:
            page = api(query, owner=owner, name=name, after=cursor)["repository"]["pullRequests"]
            nodes = page["nodes"]
            crossed = cohort == "recent" and any(pr["updatedAt"] < START for pr in nodes)
            ledger.append({"cohort": cohort, "count": len(nodes), "has_next": page["pageInfo"]["hasNextPage"],
                           "oldest_updated": min((pr["updatedAt"] for pr in nodes), default=None)})
            for pr in nodes:
                if pr["createdAt"] < END and (pr["closedAt"] is None or pr["closedAt"] >= START):
                    eligible[pr["number"]] = pr
            if crossed or not page["pageInfo"]["hasNextPage"]:
                break
            cursor = page["pageInfo"]["endCursor"]
    return [eligible[n] for n in sorted(eligible)], ledger


def timelines(prs):
    conn = f"timelineItems(first:100,itemTypes:{EVENT_TYPES}){{nodes{{{EVENT_FIELDS}}} {PAGE} }}"
    query = f"query($ids:[ID!]!){{nodes(ids:$ids){{... on PullRequest{{number {conn}}}}}}}"
    extra_query = query.replace("$ids:[ID!]!", "$ids:[ID!]!,$after:String!").replace("first:100,", "first:100,after:$after,")
    result = []
    for i in range(0, len(prs), 35):
        batch = prs[i:i+35]
        nodes = api(query, ids=[pr["id"] for pr in batch])["nodes"]
        assert [n["number"] for n in nodes] == [pr["number"] for pr in batch]
        for pr, n in zip(batch, nodes):
            item = n["timelineItems"]
            events = list(item["nodes"])
            pages = 1
            while item["pageInfo"]["hasNextPage"]:
                item = api(extra_query, ids=[pr["id"]], after=item["pageInfo"]["endCursor"])["nodes"][0]["timelineItems"]
                events.extend(item["nodes"])
                pages += 1
            result.append({**pr, "events": events, "timeline_pages": pages})
    return result


def workflows(repo):
    date = datetime.fromisoformat(START.replace("Z", "+00:00"))
    rows, ledger = [], []
    fields = ("id", "workflow_id", "name", "event", "status", "conclusion", "head_branch", "created_at",
              "run_started_at", "updated_at", "run_attempt")
    while date < datetime.fromisoformat(END.replace("Z", "+00:00")):
        lo = date.strftime("%Y-%m-%d")
        page, observed = 1, 0
        while True:
            body, _ = request_json(f"repos/{repo}/actions/runs", query={
                "event": "merge_group", "created": lo, "per_page": "100", "page": str(page)})
            total = body["total_count"]
            if total >= 1000:
                raise RuntimeError(f"Daily REST search cap at {repo} {lo}")
            runs = body["workflow_runs"]
            rows.extend({k: run.get(k) for k in fields} for run in runs)
            observed += len(runs)
            if observed == total:
                break
            if not runs or observed > total:
                raise RuntimeError(f"Unexpected workflow pagination {lo}")
            page += 1
        ledger.append({"day": lo, "total_count": total, "pages": page})
        date += timedelta(days=1)
    return rows, ledger


def fetch(repo):
    started = datetime.now(timezone.utc).isoformat()
    prs, ledger = candidates(repo)
    print(repo, "eligible PRs", len(prs), flush=True)
    rows = timelines(prs)
    runs, days = workflows(repo)
    raw = {"repo": repo, "start": START, "end": END, "started": started,
           "finished": datetime.now(timezone.utc).isoformat(), "pr_pages": ledger,
           "prs": rows, "workflows": runs, "workflow_days": days}
    path = DATA / (repo.split("/")[1] + ".json.gz")
    temp = path.with_suffix(".tmp")
    temp.write_bytes(gzip.compress(json.dumps(raw, sort_keys=True, separators=(",", ":")).encode(), mtime=0))
    temp.replace(path)
    print(repo, "saved", len(runs), flush=True)


if __name__ == "__main__":
    if not any(os.environ.get(k) for k in ("GITHUB_TOKEN", "GH_TOKEN")):
        os.environ["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    if set(sys.argv[1:]) - set(SPEC["repositories"]):
        raise ValueError("Use only preregistered repositories")
    for repo in sys.argv[1:] or SPEC["repositories"]:
        fetch(repo)
