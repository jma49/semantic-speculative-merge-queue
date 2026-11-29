"""Derived, judgement-free quantities from the stored calibration data: denominators (admissions, queued PRs,
removal reasons, merge-group runs, untested and in-flight pairs) and the per-record feature dicts that the decision
tree (eval/calibration/rules.py) and the annotation packet consume. Reads data/calibration/<stem>/*.json.gz only.
"""
from __future__ import annotations

from bisect import bisect_right
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from typing import Dict, List

from eval.calibration import gh, rules
from eval.calibration.common import DATA, END, RX, START, parent_dirs, parse_branch, stem

BAD_JOB = {"failure", "timed_out", "cancelled"}
BAD_RUN = {"failure", "timed_out", "cancelled", "startup_failure"}
OK_RUN = {"success", "skipped", "neutral"}
EXPLORATORY = ("2026-10-28T00:00:00Z", "2026-11-27T00:00:00Z")
ANCHORS = ("microsoft/TypeScript", "rust-lang/cargo")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def load_repo(repo: str) -> Dict:
    d = DATA / stem(repo)
    out = {}
    for name in ("prs", "runs", "logs", "admitted", "landings", "evidence"):
        p = d / f"{name}.json.gz"
        out[name] = gh.read_json_gz(p) if p.exists() else None
    return out


def head_updates(timeline):
    ups = []
    for i, x in enumerate(timeline):
        if x["__typename"] == "PullRequestCommit":
            ups.append((x["commit"]["committedDate"], i, x["commit"]["oid"]))
        elif x["__typename"] == "HeadRefForcePushedEvent" and x.get("afterCommit"):
            ups.append((x["createdAt"], i, x["afterCommit"]["oid"]))
    return [(t, o) for t, _, o in sorted(ups)]


def head_at(timeline, t):
    head = None
    for when, oid in head_updates(timeline):
        if when <= t:
            head = oid
    return head


# ------------------------------------------------------------------ denominators
def admissions(D) -> List[Dict]:
    default = D["prs"]["meta"]["defaultBranchRef"]["name"]
    out = []
    for pr in D["prs"]["prs"]:
        if pr["baseRefName"] != default:
            continue
        ev = sorted(pr["events"], key=lambda e: e["createdAt"])
        for i, e in enumerate(ev):
            if e["__typename"] != "AddedToMergeQueueEvent" or not (START <= e["createdAt"] < END):
                continue
            nxt = next((x for x in ev[i + 1:] if x["__typename"] in ("RemovedFromMergeQueueEvent", "MergedEvent",
                                                                       "AddedToMergeQueueEvent")), None)
            if nxt and nxt["__typename"] == "AddedToMergeQueueEvent":
                nxt = None
            reason = None
            if nxt:
                reason = (nxt.get("reason") or "").lower() if nxt["__typename"] == "RemovedFromMergeQueueEvent" else "merged"
            out.append({"pr": pr["number"], "added": e["createdAt"], "outcome_at": nxt and nxt["createdAt"],
                        "reason": reason, "created": pr["createdAt"]})
    return sorted(out, key=lambda a: (a["added"], a["pr"]))


def removal_reasons(D, default_branch=True) -> Counter:
    """Removal reasons in the window for PRs based on the default branch (default_branch=True) or on other bases."""
    c = Counter()
    default = D["prs"]["meta"]["defaultBranchRef"]["name"]
    for pr in D["prs"]["prs"]:
        if (pr["baseRefName"] == default) != default_branch:
            continue
        for e in pr["events"]:
            if e["__typename"] == "RemovedFromMergeQueueEvent" and START <= e["createdAt"] < END:
                c[(e.get("reason") or "").lower() or "none"] += 1
    return c


def window_runs(D):
    return [r for r in D["runs"]["runs"] if START <= r["created_at"] < END]


def untested_pairs(D, exclude_fallback=False, window=None):
    """{a: set(b)} per the protocol's untested-pair definition; also staleness and fallback counts."""
    land = [x for x in D["landings"]["landings"] if x["pr"]]
    times = [x["date"] for x in land]
    heads = D["admitted"]["heads"]
    pairs, fallback = defaultdict(set), 0
    for a in admissions(D):
        if window and not (window[0] <= a["added"] < window[1]):
            continue
        h = heads.get(str(a["pr"]))
        ups = [u for u in head_updates(h["timeline"]) if u[0] <= a["added"]] if h else []
        if not ups:
            fallback += 1
            if exclude_fallback:
                continue
            t_ci = a["created"]
        else:
            t_ci = ups[-1][0]
        hi = a["outcome_at"] or END
        lo_i, hi_i = bisect_right(times, t_ci), bisect_right(times, hi)
        pairs[a["pr"]] |= {x["pr"] for x in land[lo_i:hi_i] if x["pr"] != a["pr"]}
    return pairs, fallback


def chain_of(run, by_head, limit=50):
    """Group heads ahead of `run` in its queue chain (regardless of timing)."""
    out, b = [], parse_branch(run["head_branch"])[1]
    while b in by_head and len(out) < limit:
        out.append(b)
        b = parse_branch(by_head[b][0]["head_branch"])[1]
    return out


def inflight_pairs(D):
    runs = window_runs(D)
    by_head = defaultdict(list)
    for r in runs:
        by_head[r["head_sha"]].append(r)
    pairs = set()
    for r in runs:
        a, base, _ = parse_branch(r["head_branch"])
        seen = set()
        while a and base in by_head and base not in seen:
            seen.add(base)
            ahead = by_head[base]
            if max(x["updated_at"] for x in ahead) <= r["created_at"]:
                break
            b, base2, _ = parse_branch(ahead[0]["head_branch"])
            if b and b != a:
                pairs.add(tuple(sorted((a, b))))
            base = base2
    return pairs


def denominators(D) -> Dict:
    adm = admissions(D)
    runs = window_runs(D)
    pairs, fb = untested_pairs(D)
    reasons = removal_reasons(D)
    other = removal_reasons(D, default_branch=False)
    return {"admissions": len(adm), "queued_prs": len({a["pr"] for a in adm}),
            "default_branch": D["prs"]["meta"]["defaultBranchRef"]["name"],
            "removals": dict(sorted(reasons.items())), "removals_total": sum(reasons.values()),
            "failed_checks_removals": reasons.get("failed_checks", 0),
            "removals_other_bases": dict(sorted(other.items())),
            "failed_checks_removals_other_bases": other.get("failed_checks", 0),
            "merge_group_runs": len(runs), "merge_group_run_attempts": sum(r["run_attempt"] or 1 for r in runs),
            "merge_groups": len({r["head_sha"] for r in runs}),
            "untested_pairs": sum(len(v) for v in pairs.values()), "t_ci_fallback_admissions": fb,
            "inflight_pairs": len(inflight_pairs(D)),
            "eligible_prs_enumerated": D["prs"]["eligible_prs"]}


# ------------------------------------------------------------------ per-record features
def job_rows(D, run, logs):
    rows = []
    for a in run["attempts"]:
        for j in a.get("jobs", []):
            if j["conclusion"] not in BAD_JOB:
                continue
            lg = logs.get(str(j["id"]), {})
            rows.append({"workflow": run["name"], "name": j["name"], "conclusion": j["conclusion"],
                         "attempt": a["attempt"], "run_id": run["id"], "job_id": j["id"],
                         "first_failed_step": (j.get("failed_steps") or [None])[0], "failed_steps": j.get("failed_steps") or [],
                         "excerpt": lg.get("excerpt") or [], "annotations": lg.get("annotations") or [],
                         "log_status": lg.get("status"), "url": j.get("html_url") or lg.get("url"),
                         "excerpt_truncated": lg.get("excerpt_truncated")})
    return rows


def drop_cancelled_siblings(jobs):
    """Amendment-1 proposal A1: within one run attempt, a cancelled job next to a failed/timed-out job is a fail-fast
    or concurrency sibling, not a failure of its own."""
    hard = {(j.get("run_id"), j.get("attempt")) for j in jobs if j["conclusion"] in ("failure", "timed_out")}
    return [j for j in jobs if not (j["conclusion"] == "cancelled" and (j.get("run_id"), j.get("attempt")) in hard)]


def signatures_by_head(D, variant=None):
    out = defaultdict(set)
    for r in D["runs"]["runs"]:
        for a in r["attempts"]:
            jobs = [{"workflow": r["name"], "name": j["name"], "first_failed_step": (j.get("failed_steps") or [None])[0],
                     "conclusion": j["conclusion"], "run_id": r["id"], "attempt": a["attempt"]}
                    for j in a.get("jobs", []) if j["conclusion"] in BAD_JOB]
            if variant == "amendment1":
                jobs = [j for j in drop_cancelled_siblings(jobs) if not rules.is_aggregator(j)]
            for j in jobs:
                out[r["head_sha"]].add(rules.signature(j))
    return out


def record_features(D, rec, ctx, variant=None) -> Dict:
    """Judgement-free features of one record. variant=None applies the frozen definitions literally; variant=
    "amendment1" applies the proposed (not adopted) Amendment 1: A1 drop cancelled siblings of failed jobs, A3 use only
    excerpt lines matching the error/infra regexes (no context lines) for artefacts and infra matching."""
    repo_name = D["prs"]["repo"].split("/")[1]
    by_head, files, logs = ctx["by_head"], ctx["files"], ctx["logs"]
    sigs = ctx["sigs_a1"] if variant == "amendment1" else ctx["sigs"]
    runs = by_head.get(rec["group_head"], [])
    jobs = [j for r in runs for j in job_rows(D, r, logs)]
    if variant == "amendment1":
        jobs = drop_cancelled_siblings(jobs)
        jobs = [{**j, "excerpt": [l for l in j["excerpt"] if RX["error_line"].search(l) or rules.RX_A2.search(l)]}
                for j in jobs]
    bad_runs = sorted({a["conclusion"] for r in runs for a in r["attempts"] if a["conclusion"] in BAD_RUN})
    arts = rules.artefacts([l for j in jobs for l in j["excerpt"]],
                           [a.get("path") for j in jobs for a in j["annotations"]], repo_name)
    my_sigs = {rules.signature(j) for j in jobs}
    if variant == "amendment1":  # A4: aggregator jobs fail whenever anything fails; their signature carries no cause
        my_sigs = {rules.signature(j) for j in jobs if not rules.is_aggregator(j)}
    pr_files = (files.get(rec["pr"]) or {}).get("files") or []
    att = rec["pr_head_at_attempt"]
    later = rec["later_events"]
    # same-head attempts after this one and their signatures
    # head of each later attempt: the merge-group commit's second parent when the queue builds merge commits
    # (authoritative), else the timeline head at admission (committedDate proxy; unreliable after rebases)
    attempts, cur = [], None
    for x in later:
        if x["type"] == "added":
            cur = {"added": x["at"], "head": x["head"], "removal": None}
            attempts.append(cur)
        elif x["type"] == "removed" and cur is not None and cur["removal"] is None:
            cur["removal"] = x
            if x.get("pr_head"):
                cur["head"] = x["pr_head"]
    same_head_sigs, reproduced = [sorted(my_sigs)], False
    for t in attempts:
        x = t["removal"]
        if x and x["reason"] == "failed_checks" and t["head"] == att:
            s = sigs.get(x["group_head"], set())
            same_head_sigs.append(sorted(s))
            reproduced = reproduced or bool(s & my_sigs)
    readmitted = bool(attempts)
    next_head = attempts[0]["head"] if attempts else (rec["final"]["head"] if rec["final"]["state"] == "MERGED"
                                                       else rec["head_at_next_event"])
    if attempts and rec["final"]["state"] == "MERGED" and attempts[-1]["removal"] is None:
        attempts[-1]["head"] = rec["final"]["head"]
    merged_same = rec["final"]["state"] == "MERGED" and rec["final"]["head"] == att and all(
        t["head"] == att for t in attempts)
    head_changed = next_head not in (None, att) or (next_head is None and bool(rec["follow_up"]))
    fix = sorted({f for c in rec["follow_up"] if len(c["parents"]) < 2 for f in c["files"]})
    stale_res = any(len(c["parents"]) >= 2 or c["kind"] == "force_push" for c in rec["follow_up"])
    stale_c = next((c["body"] for c in rec["comments"] if RX["stale_comment"].search(c["body"] or "")), None)
    # candidates
    cands = []
    for c in rec["candidates_landed"]:
        fl = files.get(c["pr"]) or ctx["partner_files"].get(c["pr"]) if c["pr"] else None
        cands.append({"pr": c["pr"], "kind": "landed", "landed_at": c["landed_at"], "msg": c["msg"],
                      "files": (fl or {}).get("files") if fl else None})
    for c in rec["in_flight_ahead"]:
        fl = files.get(c["pr"]) or ctx["partner_files"].get(c["pr"]) if c["pr"] else None
        cands.append({"pr": c["pr"], "kind": "in_flight", "landed_at": None, "msg": "",
                      "files": (fl or {}).get("files") if fl else None})
    # concurrent same-signature failures in other PRs' groups within +-24 h
    created = min((r["created_at"] for r in runs), default=rec["removed_at"])
    lo, hi = ts(created) - timedelta(hours=24), ts(created) + timedelta(hours=24)
    chain = set(chain_of(runs[0], by_head)) if runs else set()
    conc = []
    for h, s in sigs.items():
        if h == rec["group_head"] or h in chain or not (s & my_sigs):
            continue
        other = by_head.get(h)
        if not other or not (lo <= ts(other[0]["created_at"]) <= hi):
            continue
        if rec["group_head"] in set(chain_of(other[0], by_head)):
            continue  # stacked behind this group
        opr = parse_branch(other[0]["head_branch"])[0]
        if opr is None or opr == rec["pr"]:
            continue
        ofiles = (files.get(opr) or {}).get("files")
        unrelated = ofiles is not None and bool(pr_files) and not (set(ofiles) & set(pr_files)) and \
            not (parent_dirs(ofiles) & parent_dirs(pr_files))
        conc.append({"pr": opr, "group_head": h, "signature": sorted(s & my_sigs)[0], "unrelated": unrelated})
    conc.sort(key=lambda c: (not c["unrelated"], c["pr"]))
    own = [c for c in rec["own_ci"]["check_runs"] if c.get("app") == "github-actions"] or rec["own_ci"]["check_runs"]
    bd = rec.get("base_delta_to_merge")
    if rec["final"]["state"] == "MERGED" and rec["final"].get("merge_commit_parents") and rec["group_base"] and \
            rec["final"]["merge_commit_parents"][0] == rec["group_base"]:
        bd = {"files": []}
    base = ctx["bases"].get(rec["pr"])
    return {
        "repo": rec["repo"], "pr": rec["pr"], "removed_at": rec["removed_at"], "group_head": rec["group_head"],
        "base_branch": base, "in_q_population": base == ctx["default"],
        "runs_found": bool(runs), "any_run_bad": bool(bad_runs), "bad_run_conclusions": bad_runs,
        "failing_jobs": jobs, "artefacts": arts, "pr_files": pr_files,
        "head_source": "merge-group commit parent" if len(rec["group_commit"]["parents"]) == 2 else
        "timeline proxy (squash queue; committedDate)",
        "head_changed_before_next": head_changed, "readmitted": readmitted, "next_head": next_head,
        "later_attempts": [{"added": t["added"], "head": t["head"], "outcome": (t["removal"] or {}).get("reason")}
                           for t in attempts],
        "reproduced_same_head": reproduced, "same_head_later_passed": merged_same,
        "same_head_attempt_signatures": same_head_sigs if len(same_head_sigs) > 1 else [],
        "base_delta_files": (bd or {}).get("files") if bd and not bd.get("files_truncated") else None,
        "own_ci": own, "fix_files": fix, "stale_resolution": stale_res, "stale_comment": stale_c,
        "candidates": cands, "compare_files": (rec.get("compare") or {}).get("files"),
        "concurrent_same_signature": conc, "t_ci": rec["t_ci"], "t_ci_fallback": rec["t_ci_fallback"],
        "variant": variant,
        "in_exploratory_window": rec["repo"] in ANCHORS and EXPLORATORY[0] <= rec["removed_at"] < EXPLORATORY[1],
    }


def context(D):
    by_head = defaultdict(list)
    for r in D["runs"]["runs"]:
        by_head[r["head_sha"]].append(r)
    return {"by_head": by_head, "sigs": signatures_by_head(D), "sigs_a1": signatures_by_head(D, "amendment1"),
            "files": {int(k): v for k, v in D["admitted"]["files"].items()},
            "partner_files": {int(k): v for k, v in D["evidence"]["partner_files"].items()},
            "logs": D["logs"]["jobs"], "default": D["prs"]["meta"]["defaultBranchRef"]["name"],
            "bases": {p["number"]: p["baseRefName"] for p in D["prs"]["prs"]}}


def record_id(rec) -> str:
    return f"{rec['repo']}#{rec['pr']}@{rec['removed_at']}"
