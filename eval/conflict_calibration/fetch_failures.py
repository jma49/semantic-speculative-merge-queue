"""EXPLORATORY (not a sealed run): fetch evidence for every non-success merge_group run
and every failed_checks queue removal in data/queue30 (TypeScript, Cargo).

Reads data/queue30/*.json.gz (read-only). Writes data/conflict_calibration_explore/failures_<repo>.json.gz
and raw job logs under data/conflict_calibration_explore/logs/. Uses the authenticated gh CLI.
API cost (measured): ~2 REST pages to list runs per repo, 3 REST calls per failed run + 1 per failed job log,
1 GraphQL call per PR. Total < 400 REST + < 60 GraphQL points for both repositories.
"""
from __future__ import annotations

import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/queue30"
OUT = ROOT / "data/conflict_calibration_explore"
REPOS = {"microsoft/TypeScript": "TypeScript", "rust-lang/cargo": "cargo"}
WINDOW = "2026-10-27..2026-11-27"  # one day margin; analysis filters to protocol window
BRANCH = re.compile(r"gh-readonly-queue/[^/]+/pr-(\d+)-([0-9a-f]{40})")
ERR = re.compile(r"##\[error\]|error(\[E\d+\])?:|FAILED|panicked|failures:|Error:|✗|failing|AssertionError|test result: FAILED|Process completed with exit code", re.I)

TIMELINE = """query($owner:String!,$name:String!,$n:Int!,$after:String){repository(owner:$owner,name:$name){
pullRequest(number:$n){number title state headRefOid createdAt mergedAt baseRefName mergeCommit{oid}
 author{login} changedFiles additions deletions
 timelineItems(first:100,after:$after,itemTypes:[PULL_REQUEST_COMMIT,HEAD_REF_FORCE_PUSHED_EVENT,
  ADDED_TO_MERGE_QUEUE_EVENT,REMOVED_FROM_MERGE_QUEUE_EVENT,ISSUE_COMMENT,MERGED_EVENT,
  PULL_REQUEST_REVIEW,CROSS_REFERENCED_EVENT,REFERENCED_EVENT]){
 pageInfo{hasNextPage endCursor}
 nodes{__typename
  ... on PullRequestCommit{commit{oid committedDate authoredDate messageHeadline}}
  ... on HeadRefForcePushedEvent{createdAt beforeCommit{oid} afterCommit{oid}}
  ... on AddedToMergeQueueEvent{createdAt enqueuer{login}}
  ... on RemovedFromMergeQueueEvent{createdAt reason beforeCommit{oid} actor{login}}
  ... on IssueComment{createdAt author{login} body}
  ... on PullRequestReview{createdAt author{login} body state}
  ... on CrossReferencedEvent{createdAt source{__typename ... on PullRequest{number title mergedAt} ... on Issue{number title}}}
  ... on ReferencedEvent{createdAt commit{oid messageHeadline}}
  ... on MergedEvent{createdAt commit{oid}}}}}}}"""


def gh(*args, raw=False):
    out = subprocess.run(["gh", "api", *args], capture_output=True, check=False)
    if out.returncode:
        return {"_error": out.stderr.decode(errors="replace")[:500]} if not raw else None
    return out.stdout if raw else json.loads(out.stdout)


def list_runs(repo):
    rows, page = [], 1
    while True:
        body = gh(f"repos/{repo}/actions/runs?event=merge_group&created={WINDOW}&per_page=100&page={page}")
        runs = body["workflow_runs"]
        rows += [{k: r.get(k) for k in ("id", "name", "conclusion", "status", "head_branch", "head_sha",
                                         "created_at", "updated_at", "run_attempt", "run_started_at")} for r in runs]
        if len(rows) >= body["total_count"] or not runs:
            return rows
        page += 1


def timeline(repo, number):
    owner, name = repo.split("/")
    nodes, after, meta = [], None, None
    while True:
        args = ["graphql", "-f", f"query={TIMELINE}", "-F", f"owner={owner}", "-F", f"name={name}", "-F", f"n={number}"]
        if after:
            args += ["-F", f"after={after}"]
        pr = gh(*args)["data"]["repository"]["pullRequest"]
        nodes += pr["timelineItems"]["nodes"]
        meta = {k: v for k, v in pr.items() if k != "timelineItems"}
        if not pr["timelineItems"]["pageInfo"]["hasNextPage"]:
            return {**meta, "timeline": nodes}
        after = pr["timelineItems"]["pageInfo"]["endCursor"]


def log_excerpt(repo, job_id):
    text = gh(f"repos/{repo}/actions/jobs/{job_id}/logs", raw=True)
    if text is None:
        return None, None
    path = OUT / "logs" / f"{repo.replace('/', '_')}_{job_id}.log.gz"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(text, mtime=0))
    lines = text.decode(errors="replace").splitlines()
    hits = [l[29:][:300] if re.match(r"\d{4}-\d\d-\d\dT", l) else l[:300] for l in lines if ERR.search(l)]
    return str(path.relative_to(ROOT)), hits[:80]


def main():
    for repo, stem in REPOS.items():
        q = json.loads(gzip.decompress((SRC / f"{stem}.json.gz").read_bytes()))
        runs = list_runs(repo)
        failed = [r for r in runs if r["conclusion"] not in ("success", None)]
        prs = {pr["number"] for pr in q["prs"] if any(e.get("reason") == "failed_checks" for e in pr["events"])}
        detail = []
        for run in failed:
            m = BRANCH.match(run["head_branch"] or "")
            if m:
                prs.add(int(m.group(1)))
            jobs = gh(f"repos/{repo}/actions/runs/{run['id']}/jobs?per_page=100&filter=latest")
            commit = gh(f"repos/{repo}/commits/{run['head_sha']}")
            jrows = []
            for j in jobs.get("jobs", []):
                row = {k: j.get(k) for k in ("id", "name", "conclusion", "started_at", "completed_at")}
                row["failed_steps"] = [s["name"] for s in j.get("steps", []) if s.get("conclusion") == "failure"]
                if j.get("conclusion") == "failure":
                    row["annotations"] = gh(f"repos/{repo}/check-runs/{j['id']}/annotations")
                    row["log_path"], row["log_hits"] = log_excerpt(repo, j["id"])
                jrows.append(row)
            detail.append({**run, "jobs": jrows,
                           "commit": {"parents": [p["sha"] for p in commit.get("parents", [])],
                                      "message": commit.get("commit", {}).get("message", "")[:2000],
                                      "files": [f["filename"] for f in commit.get("files", [])]}})
            print(repo, run["id"], run["conclusion"], len(jrows), flush=True)
        timelines = {n: timeline(repo, n) for n in sorted(prs)}
        files = {}
        for n in sorted(prs):
            body = gh("--paginate", "--slurp", f"repos/{repo}/pulls/{n}/files?per_page=100")
            body = [f for page in body for f in page] if isinstance(body, list) else body
            files[n] = [f["filename"] for f in body] if isinstance(body, list) else body
        out = {"repo": repo, "exploratory": True, "runs": runs, "failed_runs": detail,
               "pr_timelines": timelines, "pr_files": files}
        (OUT / f"failures_{stem}.json.gz").write_bytes(
            gzip.compress(json.dumps(out, sort_keys=True).encode(), mtime=0))
        print(repo, "runs", len(runs), "failed", len(failed), "prs", len(prs), flush=True)


if __name__ == "__main__":
    sys.exit(main())
