"""Collect the pre-registered merge-queue evidence for one or more selected repositories.

Generalizes eval/queue30/fetch.py and the exploratory eval/conflict_calibration/fetch_*.py scripts. Every API
response is cached on disk by eval/calibration/gh.py, so an interrupted run resumes where it stopped; the outputs
are rewritten deterministically from the cache.

Stages (all per repository, output under data/calibration/<owner>_<name>/):
  queue     PR enumeration (open + updated since window start), queue add/remove events of every eligible PR
            -> prs.json.gz
  runs      every merge_group workflow run created in the window (+-1 day margin), every attempt, and the jobs of
            every attempt that did not succeed -> runs.json.gz
  logs      trimmed error excerpts (with URLs and full-log SHA-256) and annotations of every failing job of the
            runs tied to a failed_checks removal, oldest first because logs expire after 90 days -> logs.json.gz
  admitted  head-update timelines, comments (failure PRs only) and complete file lists of every admitted PR
            -> admitted.json.gz
  landings  default-branch first-parent history covering every admission's staleness window, attributed to PRs
            -> landings.json.gz
  evidence  per failed_checks removal: group commit and chain, own CI on the attempted head, compare ranges,
            follow-up commits with files, candidate partners with files -> evidence.json.gz

Usage: python3 eval/calibration/fetch_queue.py [--stage S ...] [repo ...]   (repos default to the protocol list)
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from bisect import bisect_right
from datetime import datetime, timedelta, timezone

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.calibration import gh  # noqa: E402
from eval.calibration.common import (DATA, END, PROTOCOL, RX, START, parse_branch, repos, stem)  # noqa: E402

PAGE = "pageInfo{endCursor hasNextPage}"
MARGIN = timedelta(days=1)
FOLLOW_DAYS = 14
EXCERPT_MAX = 160
CONTEXT = 2
LOOKBACK = timedelta(days=PROTOCOL["window"]["landing_lookback_days"])
OK = {"success", "skipped", "neutral"}
BAD = {"failure", "timed_out", "cancelled", "startup_failure", "action_required", "stale"}


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def out_dir(repo):
    d = DATA / stem(repo)
    d.mkdir(parents=True, exist_ok=True)
    return d


def load(repo, name):
    return gh.read_json_gz(out_dir(repo) / f"{name}.json.gz")


def save(repo, name, obj):
    sha = gh.write_json_gz(out_dir(repo) / f"{name}.json.gz", obj)
    print(f"[{repo}] wrote {name}.json.gz sha256={sha[:12]}", flush=True)


# ---------------------------------------------------------------- queue events
PR_FIELDS = "id number createdAt closedAt updatedAt state baseRefName isDraft"
EVENTS = """__typename
 ... on AddedToMergeQueueEvent{id createdAt enqueuer{login} actor{login}}
 ... on RemovedFromMergeQueueEvent{id createdAt reason actor{login} enqueuer{login} beforeCommit{oid}}
 ... on MergedEvent{id createdAt commit{oid}}"""
EVENT_TYPES = "[ADDED_TO_MERGE_QUEUE_EVENT, REMOVED_FROM_MERGE_QUEUE_EVENT, MERGED_EVENT]"


def enumerate_prs(repo):
    owner, name = repo.split("/")
    eligible, ledger = {}, []
    for cohort, selector in (("open", "states:OPEN,orderBy:{field:CREATED_AT,direction:DESC}"),
                             ("recent", "orderBy:{field:UPDATED_AT,direction:DESC}")):
        q = f"""query($owner:String!,$name:String!,$after:String){{repository(owner:$owner,name:$name){{
        pullRequests(first:100,after:$after,{selector}){{nodes{{{PR_FIELDS}}} {PAGE}}}}}}}"""
        cursor, pages = None, 0
        while True:
            page = gh.graphql(q, {"owner": owner, "name": name, "after": cursor})["repository"]["pullRequests"]
            pages += 1
            nodes = page["nodes"]
            for pr in nodes:
                if pr["createdAt"] < END and (pr["closedAt"] is None or pr["closedAt"] >= START):
                    eligible[pr["number"]] = pr
            crossed = cohort == "recent" and any(pr["updatedAt"] < START for pr in nodes)
            if crossed or not page["pageInfo"]["hasNextPage"]:
                break
            cursor = page["pageInfo"]["endCursor"]
        ledger.append({"cohort": cohort, "pages": pages})
    return [eligible[n] for n in sorted(eligible)], ledger


def queue_events(prs):
    conn = f"timelineItems(first:100,itemTypes:{EVENT_TYPES}){{nodes{{{EVENTS}}} {PAGE}}}"
    q = f"query($ids:[ID!]!){{nodes(ids:$ids){{... on PullRequest{{number {conn}}}}}}}"
    more = f"""query($id:ID!,$after:String!){{node(id:$id){{... on PullRequest{{
      timelineItems(first:100,after:$after,itemTypes:{EVENT_TYPES}){{nodes{{{EVENTS}}} {PAGE}}}}}}}}}"""
    out = []
    for i in range(0, len(prs), 35):
        batch = prs[i:i + 35]
        nodes = gh.graphql(q, {"ids": [p["id"] for p in batch]})["nodes"]
        assert [n["number"] for n in nodes] == [p["number"] for p in batch]
        for pr, n in zip(batch, nodes):
            item = n["timelineItems"]
            events = list(item["nodes"])
            while item["pageInfo"]["hasNextPage"]:
                item = gh.graphql(more, {"id": pr["id"], "after": item["pageInfo"]["endCursor"]})["node"]["timelineItems"]
                events.extend(item["nodes"])
            out.append({**pr, "events": events})
    return out


def stage_queue(repo):
    meta = gh.graphql("""query($o:String!,$n:String!){repository(owner:$o,name:$n){defaultBranchRef{name}
      primaryLanguage{name} stargazerCount mergeQueue{url}}}""", {"o": repo.split("/")[0], "n": repo.split("/")[1]})
    prs, ledger = enumerate_prs(repo)
    rows = queue_events(prs)
    save(repo, "prs", {"repo": repo, "window": [START, END], "meta": meta["repository"], "enumeration": ledger,
                       "eligible_prs": len(rows), "prs": rows})


def admissions(repo):
    """In-window admissions on the default branch with their outcome (first later removal or merge)."""
    q = load(repo, "prs")
    default = q["meta"]["defaultBranchRef"]["name"]
    adm = []
    for pr in q["prs"]:
        ev = sorted(pr["events"], key=lambda e: e["createdAt"])
        for i, e in enumerate(ev):
            if e["__typename"] != "AddedToMergeQueueEvent" or not (START <= e["createdAt"] < END):
                continue
            if pr["baseRefName"] != default:
                continue
            nxt = next((x for x in ev[i + 1:] if x["__typename"] in ("RemovedFromMergeQueueEvent", "MergedEvent",
                                                                       "AddedToMergeQueueEvent")), None)
            if nxt and nxt["__typename"] == "AddedToMergeQueueEvent":
                nxt = None
            adm.append({"pr": pr["number"], "added": e["createdAt"],
                        "outcome_at": nxt and nxt["createdAt"],
                        "reason": (nxt.get("reason") or "").lower() if nxt and nxt["__typename"] ==
                        "RemovedFromMergeQueueEvent" else ("merged" if nxt else None),
                        "group_head": ((nxt or {}).get("beforeCommit") or {}).get("oid")})
    return default, adm


# ---------------------------------------------------------------- runs
RUN_FIELDS = ("id", "workflow_id", "name", "path", "event", "status", "conclusion", "head_branch", "head_sha",
              "created_at", "run_started_at", "updated_at", "run_attempt", "html_url")
JOB_FIELDS = ("id", "name", "status", "conclusion", "started_at", "completed_at", "run_attempt", "html_url",
              "workflow_name", "runner_name", "labels")


def slim_run(r):
    return {k: r.get(k) for k in RUN_FIELDS}


def jobs_of(repo, run_id, attempt):
    try:
        jobs, _, _ = gh.rest_pages(f"repos/{repo}/actions/runs/{run_id}/attempts/{attempt}/jobs", {}, "jobs",
                                   retries=2)
    except RuntimeError:  # very large matrices time out server-side (502) at 100 per page
        jobs, _, _ = gh.rest_pages(f"repos/{repo}/actions/runs/{run_id}/attempts/{attempt}/jobs", {}, "jobs",
                                   per_page=30)
    out = []
    for j in jobs:
        row = {k: j.get(k) for k in JOB_FIELDS}
        steps = j.get("steps") or []
        row["steps"] = [{"number": s.get("number"), "name": s.get("name"), "conclusion": s.get("conclusion")}
                        for s in steps]
        row["failed_steps"] = [s.get("name") for s in steps if s.get("conclusion") in ("failure", "timed_out",
                                                                                         "cancelled")]
        out.append(row)
    return sorted(out, key=lambda j: j["id"])


def stage_runs(repo):
    lo, hi = ts(START) - MARGIN, ts(END) + MARGIN
    runs, days = [], []
    d = lo
    while d < hi:
        day = d.strftime("%Y-%m-%d")
        items, total, pages = gh.rest_pages(f"repos/{repo}/actions/runs", {"event": "merge_group", "created": day},
                                            "workflow_runs")
        if total is not None and total >= 1000:
            raise RuntimeError(f"{repo} {day}: {total} runs exceeds the 1000-result list cap; split by hour")
        if total is not None and len(items) != total:
            raise RuntimeError(f"{repo} {day}: listed {len(items)} of {total}")
        runs.extend(slim_run(r) for r in items)
        days.append({"day": day, "total_count": total, "pages": pages})
        d += timedelta(days=1)
    runs = sorted({r["id"]: r for r in runs}.values(), key=lambda r: r["id"])
    for r in runs:
        attempts = []
        for k in range(1, (r["run_attempt"] or 1) + 1):
            a = r if k == r["run_attempt"] else slim_run(gh.rest(f"repos/{repo}/actions/runs/{r['id']}/attempts/{k}"))
            a = {**{x: a.get(x) for x in ("conclusion", "status", "run_started_at", "updated_at")}, "attempt": k}
            if a["conclusion"] not in OK:
                a["jobs"] = jobs_of(repo, r["id"], k)
            attempts.append(a)
        r["attempts"] = attempts
    save(repo, "runs", {"repo": repo, "listed_days": days, "runs": runs})


# ---------------------------------------------------------------- logs
def excerpt(text):
    """Trim a job log to lines matching the error or infra regex (+-CONTEXT lines), max EXCERPT_MAX lines."""
    lines = []
    for raw in text.splitlines():
        line = re.sub(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ?", "", raw)
        line = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", line)
        lines.append(line[:400])
    keep = set()
    for i, line in enumerate(lines):
        if RX["error_line"].search(line) or RX["infra"].search(line):
            if "ubuntu-latest label will migrate" in line:
                continue
            keep.update(range(max(0, i - CONTEXT), min(len(lines), i + CONTEXT + 1)))
    out, last = [], -2
    for i in sorted(keep):
        if i != last + 1 and out:
            out.append("...")
        out.append(lines[i])
        last = i
    truncated = len(out) > EXCERPT_MAX
    if truncated:  # keep head and tail: first errors and the final summary
        out = out[:EXCERPT_MAX // 2] + ["... [excerpt truncated] ..."] + out[-EXCERPT_MAX // 2:]
    return out, truncated, len(lines)


def failed_checks_heads(repo):
    _, adm = admissions(repo)
    q = load(repo, "prs")
    heads = set()
    for pr in q["prs"]:
        for e in pr["events"]:
            if e["__typename"] == "RemovedFromMergeQueueEvent" and (e.get("reason") or "").lower() == "failed_checks" \
                    and START <= e["createdAt"] < END and (e.get("beforeCommit") or {}).get("oid"):
                heads.add(e["beforeCommit"]["oid"])
    return heads


def stage_logs(repo):
    runs = load(repo, "runs")["runs"]
    heads = failed_checks_heads(repo)
    todo = []
    for r in runs:
        if r["head_sha"] not in heads:
            continue
        for a in r["attempts"]:
            for j in a.get("jobs", []):
                if j["conclusion"] in BAD - {"skipped"}:
                    todo.append((r["created_at"], j["id"], r["id"], a["attempt"]))
    todo.sort()
    out = {}
    for n, (_, job_id, run_id, attempt) in enumerate(todo):
        data, status, url = gh.job_log(repo, job_id)
        row = {"run_id": run_id, "attempt": attempt, "status": status, "url": url}
        if data is not None:
            text = data.decode("utf-8", errors="replace")
            row["excerpt"], row["excerpt_truncated"], row["log_lines"] = excerpt(text)
            row["log_sha256"] = hashlib.sha256(data).hexdigest()
        ann = gh.rest(f"repos/{repo}/check-runs/{job_id}/annotations", {"per_page": 100}, allow_status=(404, 403))
        row["annotations"] = [] if isinstance(ann, dict) else [
            {k: a.get(k) for k in ("path", "start_line", "annotation_level", "title", "message")} for a in ann][:50]
        for a in row["annotations"]:
            a["message"] = (a.get("message") or "")[:600]
        out[str(job_id)] = row
        if n % 25 == 0:
            print(f"[{repo}] logs {n}/{len(todo)} {gh.STATS}", flush=True)
    save(repo, "logs", {"repo": repo, "jobs": out})


# ---------------------------------------------------------------- admitted PRs
HEAD_ITEMS = "[PULL_REQUEST_COMMIT, HEAD_REF_FORCE_PUSHED_EVENT, MERGED_EVENT, CLOSED_EVENT, REOPENED_EVENT]"
HEAD_NODES = """__typename ... on PullRequestCommit{commit{oid committedDate pushedDate messageHeadline
  parents(first:2){nodes{oid}}}}
 ... on HeadRefForcePushedEvent{createdAt beforeCommit{oid} afterCommit{oid committedDate}}
 ... on MergedEvent{createdAt commit{oid}} ... on ClosedEvent{createdAt} ... on ReopenedEvent{createdAt}"""
TALK_ITEMS = "[ISSUE_COMMENT, PULL_REQUEST_REVIEW, CROSS_REFERENCED_EVENT, REFERENCED_EVENT]"
TALK_NODES = """__typename ... on IssueComment{createdAt author{login} authorAssociation body url}
 ... on PullRequestReview{createdAt author{login} authorAssociation body state url}
 ... on CrossReferencedEvent{createdAt source{__typename ... on PullRequest{number title mergedAt}
   ... on Issue{number title}}}
 ... on ReferencedEvent{createdAt commit{oid messageHeadline}}"""
PR_META = """number title url state headRefOid createdAt mergedAt closedAt baseRefName author{login}
 changedFiles additions deletions mergeCommit{oid}"""


def timeline_batch(ids, items, nodes):
    q = f"""query($ids:[ID!]!){{nodes(ids:$ids){{... on PullRequest{{id {PR_META}
      timelineItems(first:100,itemTypes:{items}){{nodes{{{nodes}}} {PAGE}}}}}}}}}"""
    more = f"""query($id:ID!,$after:String!){{node(id:$id){{... on PullRequest{{
      timelineItems(first:100,after:$after,itemTypes:{items}){{nodes{{{nodes}}} {PAGE}}}}}}}}}"""
    res = {}
    for i in range(0, len(ids), 20):
        for n in gh.graphql(q, {"ids": ids[i:i + 20]})["nodes"]:
            item = n.pop("timelineItems")
            tl = list(item["nodes"])
            while item["pageInfo"]["hasNextPage"]:
                item = gh.graphql(more, {"id": n["id"], "after": item["pageInfo"]["endCursor"]})["node"]["timelineItems"]
                tl.extend(item["nodes"])
            res[n["number"]] = {**n, "timeline": tl}
    return res


FILES_Q = """query($ids:[ID!]!){nodes(ids:$ids){... on PullRequest{number changedFiles
  files(first:100){nodes{path} pageInfo{hasNextPage endCursor}}}}}"""
FILES_MORE = """query($id:ID!,$after:String!){node(id:$id){... on PullRequest{
  files(first:100,after:$after){nodes{path} pageInfo{hasNextPage endCursor}}}}}"""


def pr_files(ids):
    """Complete path lists by GraphQL pagination; count-checked against changedFiles (3000-path API cap flagged)."""
    out = {}
    for i in range(0, len(ids), 25):
        nodes = gh.graphql(FILES_Q, {"ids": ids[i:i + 25]})["nodes"]
        for pid, n in zip(ids[i:i + 25], nodes):
            if n is None:
                continue
            page, files = n["files"], []
            while True:
                files.extend(f["path"] for f in page["nodes"])
                if not page["pageInfo"]["hasNextPage"]:
                    break
                page = gh.graphql(FILES_MORE, {"id": pid, "after": page["pageInfo"]["endCursor"]})["node"]["files"]
            out[n["number"]] = {"files": sorted(set(files)), "changed_files": n["changedFiles"],
                                "complete": len(set(files)) == n["changedFiles"]}
    return out


def stage_admitted(repo):
    q = load(repo, "prs")
    _, adm = admissions(repo)
    ids = {p["number"]: p["id"] for p in q["prs"]}
    admitted = sorted({a["pr"] for a in adm})
    failing = sorted({a["pr"] for a in adm if a["reason"] == "failed_checks"})
    for pr in q["prs"]:  # failed_checks removals whose admission preceded the window still count as records
        for e in pr["events"]:
            if e["__typename"] == "RemovedFromMergeQueueEvent" and (e.get("reason") or "").lower() == "failed_checks" \
                    and START <= e["createdAt"] < END:
                failing.append(pr["number"])
    failing = sorted(set(failing))
    need = sorted(set(admitted) | set(failing))
    heads = timeline_batch([ids[n] for n in need], HEAD_ITEMS, HEAD_NODES)
    talk = timeline_batch([ids[n] for n in failing], TALK_ITEMS, TALK_NODES)
    for n, t in talk.items():
        for it in t["timeline"]:
            if it.get("body"):
                it["body"] = it["body"][:3000]
    files = pr_files([ids[n] for n in need])
    save(repo, "admitted", {"repo": repo, "admitted": admitted, "failing": failing,
                            "heads": {str(k): v for k, v in heads.items()},
                            "talk": {str(k): v["timeline"] for k, v in talk.items()},
                            "files": {str(k): v for k, v in files.items()}})


# ---------------------------------------------------------------- landings
def head_updates(timeline):
    """(time, oid, kind) head updates; commit times are committedDate (a proxy for push time); ties keep timeline
    order. Rebased history is visible only through force-push events, so callers prefer merge-group parents."""
    ups = []
    for i, x in enumerate(timeline):
        if x["__typename"] == "PullRequestCommit":
            ups.append((x["commit"]["committedDate"], i, x["commit"]["oid"], "commit"))
        elif x["__typename"] == "HeadRefForcePushedEvent" and x.get("afterCommit"):
            ups.append((x["createdAt"], i, x["afterCommit"]["oid"], "force_push"))
    return [(t, o, k) for t, _, o, k in sorted(ups)]


LANDING_PR = [re.compile(r"\(#(\d+)\)\s*$"), re.compile(r"^Merge pull request #(\d+)\b"),
              re.compile(r"^Auto merge of #(\d+)\b")]
ASSOC = """query($o:String!,$n:String!,$oids:[GitObjectID!]!){repository(owner:$o,name:$n){%s}}"""


def stage_landings(repo):
    q = load(repo, "prs")
    a = load(repo, "admitted")
    default = q["meta"]["defaultBranchRef"]["name"]
    created = {p["number"]: p["createdAt"] for p in q["prs"]}
    earliest = ts(START)
    for n, h in a["heads"].items():
        ups = head_updates(h["timeline"])
        t = ts(ups[0][0]) if ups else ts(created.get(int(n), START))
        earliest = min(earliest, t)
    since = max(earliest, ts(START) - LOOKBACK) - timedelta(days=1)
    commits, _, pages = gh.rest_pages(f"repos/{repo}/commits", {"sha": default, "since": iso(since),
                                                                 "until": END}, None, max_pages=2000)
    by_sha = {c["sha"]: c for c in commits}
    # first-parent chain from the tip at the window end
    chain, sha = [], commits[0]["sha"] if commits else None
    while sha in by_sha:
        c = by_sha[sha]
        chain.append(c)
        sha = c["parents"][0]["sha"] if c["parents"] else None
    rows, unmatched = [], []
    for c in chain:
        msg = c["commit"]["message"].splitlines()[0] if c["commit"]["message"] else ""
        pr = None
        for rx in LANDING_PR:
            m = rx.search(msg)
            if m:
                pr = int(m.group(1))
                break
        rows.append({"sha": c["sha"], "date": c["commit"]["committer"]["date"], "parents": len(c["parents"]),
                     "msg": msg[:200], "pr": pr, "attributed_by": "message" if pr else None})
        if pr is None:
            unmatched.append(c["sha"])
    owner, name = repo.split("/")
    found = {}
    for i in range(0, len(unmatched), 40):
        part = unmatched[i:i + 40]
        body = " ".join(f'c{j}:object(oid:"{s}"){{... on Commit{{oid associatedPullRequests(first:3){{nodes{{number '
                        f'mergedAt baseRefName}}}}}}}}' for j, s in enumerate(part))
        data = gh.graphql(f"query{{repository(owner:\"{owner}\",name:\"{name}\"){{{body}}}}}")["repository"]
        for j, s in enumerate(part):
            nodes = ((data.get(f"c{j}") or {}).get("associatedPullRequests") or {}).get("nodes") or []
            merged = [x["number"] for x in nodes if x.get("mergedAt") and x.get("baseRefName") == default]
            if len(merged) == 1:
                found[s] = merged[0]
    for r in rows:
        if r["pr"] is None and r["sha"] in found:
            r["pr"], r["attributed_by"] = found[r["sha"]], "associatedPullRequests"
    rows.sort(key=lambda r: (r["date"], r["sha"]))
    save(repo, "landings", {"repo": repo, "branch": default, "since": iso(since), "until": END,
                            "commit_pages": pages, "commits_listed": len(commits),
                            "first_parent_commits": len(rows), "unattributed": sum(r["pr"] is None for r in rows),
                            "landings": rows})


# ---------------------------------------------------------------- evidence per failed_checks removal
def head_at(timeline, t):
    head = None
    for when, oid, _ in head_updates(timeline):
        if when <= t:
            head = oid
    return head


def stage_evidence(repo):
    q = load(repo, "prs")
    runs = load(repo, "runs")["runs"]
    a = load(repo, "admitted")
    land = load(repo, "landings")["landings"]
    default = q["meta"]["defaultBranchRef"]["name"]
    by_head = {}
    for r in runs:
        by_head.setdefault(r["head_sha"], []).append(r)
    ids = {p["number"]: p["id"] for p in q["prs"]}
    times = [x["date"] for x in land]
    files = {int(k): v for k, v in a["files"].items()}
    records = []
    for pr in q["prs"]:
        ev = sorted(pr["events"], key=lambda e: e["createdAt"])
        for i, e in enumerate(ev):
            if not (e["__typename"] == "RemovedFromMergeQueueEvent" and (e.get("reason") or "").lower() ==
                    "failed_checks" and START <= e["createdAt"] < END):
                continue
            n = pr["number"]
            tl = a["heads"][str(n)]["timeline"]
            add = next((x for x in reversed(ev[:i]) if x["__typename"] == "AddedToMergeQueueEvent"), None)
            g = (e.get("beforeCommit") or {}).get("oid")
            rec = {"repo": repo, "pr": n, "removed_at": e["createdAt"], "added_at": add and add["createdAt"],
                   "group_head": g, "removal_actor": (e.get("actor") or {}).get("login")}
            group_runs = by_head.get(g, [])
            rec["run_ids"] = [r["id"] for r in group_runs]
            commit = gh.rest(f"repos/{repo}/commits/{g}", allow_status=(404, 422)) if g else {"_status": None}
            parents = [p["sha"] for p in commit.get("parents", [])]
            rec["group_commit"] = {"parents": parents, "message": (commit.get("commit") or {}).get("message", "")[:1500],
                                   "files_count": len(commit.get("files") or [])}
            branch = next((r["head_branch"] for r in group_runs if r.get("head_branch")), None)
            _, base_sha, _ = parse_branch(branch)
            rec["group_base"] = base_sha or (parents[0] if parents else None)
            att_head = parents[1] if len(parents) == 2 else head_at(tl, rec["added_at"] or e["createdAt"])
            rec["pr_head_at_attempt"] = att_head
            # chain of entries ahead in the same group still running at this run's creation
            created = min((r["created_at"] for r in group_runs), default=None)
            chain, b, seen = [], base_sha, set()
            while b in by_head and b not in seen and created:
                seen.add(b)
                ahead = by_head[b]
                if max(x["updated_at"] for x in ahead) <= created:
                    break
                p2, b2, _ = parse_branch(ahead[0]["head_branch"])
                chain.append({"pr": p2, "group_head": b, "conclusions": sorted({x["conclusion"] or "none" for x in ahead})})
                b = b2
            rec["in_flight_ahead"] = chain
            # staleness: last head update at or before admission
            ups = [u for u in head_updates(tl) if u[0] <= (rec["added_at"] or e["createdAt"])]
            rec["t_ci"] = ups[-1][0] if ups else a["heads"][str(n)]["createdAt"]
            rec["t_ci_fallback"] = not ups
            # own CI on the attempted head
            own = {"check_runs": [], "workflow_runs": []}
            if att_head:
                cr, _, _ = gh.rest_pages(f"repos/{repo}/commits/{att_head}/check-runs", {"filter": "all"}, "check_runs")
                own["check_runs"] = sorted(({"name": c["name"], "conclusion": c["conclusion"], "status": c["status"],
                                             "app": (c.get("app") or {}).get("slug"),
                                             "started_at": c.get("started_at"), "url": c.get("html_url")}
                                            for c in cr), key=lambda c: (c["name"], c["started_at"] or ""))
                wr, _, _ = gh.rest_pages(f"repos/{repo}/actions/runs", {"head_sha": att_head}, "workflow_runs")
                own["workflow_runs"] = sorted(({"id": w["id"], "name": w["name"], "event": w["event"],
                                                "conclusion": w["conclusion"], "created_at": w["created_at"]}
                                               for w in wr), key=lambda w: w["id"])
            rec["own_ci"] = own
            # compare: commits on the group base that the attempted head had never been tested with
            if att_head and base_sha:
                cmp = gh.rest(f"repos/{repo}/compare/{att_head}...{base_sha}", allow_status=(404, 422))
                if "_status" not in cmp:
                    rec["compare"] = {"merge_base": (cmp.get("merge_base_commit") or {}).get("sha"),
                                      "merge_base_date": ((cmp.get("merge_base_commit") or {}).get("commit") or {})
                                      .get("committer", {}).get("date"),
                                      "ahead_by": cmp.get("ahead_by"), "files": sorted(f["filename"] for f in cmp.get("files", [])),
                                      "files_truncated": len(cmp.get("files", [])) >= 300,
                                      "commits": [{"sha": c["sha"], "date": c["commit"]["committer"]["date"],
                                                   "msg": c["commit"]["message"].splitlines()[0][:160]}
                                                  for c in cmp.get("commits", [])][-250:]}
            # follow-up: head changes after removal until the next admission / merge / close (max FOLLOW_DAYS)
            nxt = next((x for x in ev[i + 1:] if x["__typename"] in ("AddedToMergeQueueEvent", "MergedEvent")), None)
            horizon = nxt["createdAt"] if nxt else iso(ts(e["createdAt"]) + timedelta(days=FOLLOW_DAYS))
            rec["next_event"] = nxt and {"type": nxt["__typename"], "at": nxt["createdAt"]}
            fu = [u for u in head_updates(tl) if e["createdAt"] < u[0] <= horizon]
            follow = []
            for when, oid, kind in fu[:10]:
                c = gh.rest(f"repos/{repo}/commits/{oid}", allow_status=(404, 422))
                follow.append({"at": when, "oid": oid, "kind": kind,
                               "headline": ((c.get("commit") or {}).get("message") or "").splitlines()[0][:200]
                               if (c.get("commit") or {}).get("message") else "",
                               "parents": [p["sha"] for p in c.get("parents", [])],
                               "files": sorted(f["filename"] for f in c.get("files", []))[:300]})
            rec["follow_up"] = follow
            rec["follow_up_total"] = len(fu)
            rec["head_at_next_event"] = head_at(tl, nxt["createdAt"]) if nxt else None
            # later attempts and outcome
            later = []
            for x in ev[i + 1:]:
                if x["__typename"] == "AddedToMergeQueueEvent":
                    later.append({"type": "added", "at": x["createdAt"], "head": head_at(tl, x["createdAt"])})
                elif x["__typename"] == "RemovedFromMergeQueueEvent":
                    gh_ = (x.get("beforeCommit") or {}).get("oid")
                    gc = gh.rest(f"repos/{repo}/commits/{gh_}", allow_status=(404, 422)) if gh_ else {}
                    gp = [p["sha"] for p in gc.get("parents", [])]
                    later.append({"type": "removed", "at": x["createdAt"], "reason": (x.get("reason") or "").lower(),
                                  "group_head": gh_, "group_parents": gp,
                                  "pr_head": gp[1] if len(gp) == 2 else None})
                elif x["__typename"] == "MergedEvent":
                    later.append({"type": "merged", "at": x["createdAt"], "commit": (x.get("commit") or {}).get("oid")})
            rec["later_events"] = later
            meta = a["heads"][str(n)]
            rec["final"] = {"state": meta["state"], "head": meta["headRefOid"], "merged_at": meta["mergedAt"],
                            "merge_commit": (meta.get("mergeCommit") or {}).get("oid")}
            if meta.get("mergeCommit"):
                mc = gh.rest(f"repos/{repo}/commits/{meta['mergeCommit']['oid']}", allow_status=(404, 422))
                rec["final"]["merge_commit_parents"] = [p["sha"] for p in mc.get("parents", [])]
                pb = rec["final"]["merge_commit_parents"][0] if rec["final"]["merge_commit_parents"] else None
                if pb and rec["group_base"] and pb != rec["group_base"]:
                    d = gh.rest(f"repos/{repo}/compare/{rec['group_base']}...{pb}", allow_status=(404, 422))
                    rec["base_delta_to_merge"] = None if "_status" in d else {
                        "ahead_by": d.get("ahead_by"), "files": sorted(f["filename"] for f in d.get("files", [])),
                        "files_truncated": len(d.get("files", [])) >= 300}
            # comments between removal and the next admission (or + 7 days)
            until = nxt["createdAt"] if nxt else iso(ts(e["createdAt"]) + timedelta(days=7))
            rec["comments"] = [{"at": it["createdAt"], "type": it["__typename"],
                                "author": (it.get("author") or {}).get("login"),
                                "association": it.get("authorAssociation"), "body": (it.get("body") or "")[:1500],
                                "url": it.get("url")}
                               for it in a["talk"].get(str(n), [])
                               if it["__typename"] in ("IssueComment", "PullRequestReview")
                               and e["createdAt"] <= it["createdAt"] <= until and (it.get("body") or "").strip()]
            rec["xrefs"] = [it for it in a["talk"].get(str(n), []) if it["__typename"] in
                            ("CrossReferencedEvent", "ReferencedEvent") and e["createdAt"] <= it["createdAt"] <= until]
            # candidate partners: landings in (t_ci, group creation]
            hi = created or e["createdAt"]
            lo_i, hi_i = bisect_right(times, rec["t_ci"]), bisect_right(times, hi)
            cands = [x for x in land[lo_i:hi_i] if x["pr"] != n]
            rec["candidates_landed"] = [{"pr": x["pr"], "sha": x["sha"], "landed_at": x["date"], "msg": x["msg"]}
                                        for x in cands]
            records.append(rec)
    # file lists for candidate partners and in-flight entries not yet known
    want = sorted({c["pr"] for r in records for c in r["candidates_landed"] if c["pr"]} |
                  {c["pr"] for r in records for c in r["in_flight_ahead"] if c["pr"]})
    missing = [w for w in want if w not in files]
    owner, name = repo.split("/")
    pid = {}
    for i in range(0, len(missing), 50):
        part = missing[i:i + 50]
        body = " ".join(f"p{w}:pullRequest(number:{w}){{id number}}" for w in part)
        data = gh.graphql(f"query{{repository(owner:\"{owner}\",name:\"{name}\"){{{body}}}}}")["repository"]
        for w in part:
            if data.get(f"p{w}"):
                pid[w] = data[f"p{w}"]["id"]
    extra = pr_files([pid[w] for w in missing if w in pid])
    save(repo, "evidence", {"repo": repo, "default_branch": default, "records": records,
                            "partner_files": {str(k): v for k, v in extra.items()},
                            "pr_ids_known": len(ids)})


STAGES = {"queue": stage_queue, "runs": stage_runs, "logs": stage_logs, "admitted": stage_admitted,
          "landings": stage_landings, "evidence": stage_evidence}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", action="append", choices=list(STAGES))
    ap.add_argument("repo", nargs="*")
    args = ap.parse_args()
    allowed = repos()
    targets = args.repo or allowed
    if set(targets) - set(allowed):
        raise SystemExit("only pre-registered repositories may be fetched")
    for repo in targets:
        for s in args.stage or list(STAGES):
            started = datetime.now(timezone.utc).isoformat()
            STAGES[s](repo)
            print(f"[{repo}] stage {s} done (started {started}) {gh.STATS}", flush=True)


if __name__ == "__main__":
    main()
