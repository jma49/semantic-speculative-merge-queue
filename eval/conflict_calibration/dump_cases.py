"""EXPLORATORY: print a per-case evidence dossier for every failed_checks removal (and every failed
merge_group run) so that cases can be classified by hand. Output: data/conflict_calibration_explore/cases_<repo>.txt
and a machine-readable cases_<repo>.json with the derived (non-judgement) features.
"""
from __future__ import annotations

import gzip
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
BR = re.compile(r".*/pr-(\d+)-([0-9a-f]{40})")
START, END = "2026-10-28T00:00:00Z", "2026-11-27T00:00:00Z"


def head_at(timeline, t):
    """PR head before time t from commit/force-push timeline items (best effort)."""
    head = None
    for it in timeline:
        if it["__typename"] == "PullRequestCommit" and it["commit"]["committedDate"] <= t:
            head = it["commit"]["oid"]
        if it["__typename"] == "HeadRefForcePushedEvent" and it["createdAt"] <= t and it.get("afterCommit"):
            head = it["afterCommit"]["oid"]
    return head


def changes_between(timeline, lo, hi):
    out = []
    for it in timeline:
        if it["__typename"] == "PullRequestCommit" and lo < it["commit"]["committedDate"] <= hi:
            out.append(("commit", it["commit"]["committedDate"], it["commit"]["oid"][:10], it["commit"]["messageHeadline"][:90]))
        if it["__typename"] == "HeadRefForcePushedEvent" and lo < it["createdAt"] <= hi:
            out.append(("force-push", it["createdAt"], (it.get("afterCommit") or {}).get("oid", "")[:10], ""))
    return out


def main(stem):
    d = json.loads(gzip.decompress((OUT / f"failures_{stem}.json.gz").read_bytes()))
    runs = d["runs"]
    by_head = {r["head_sha"]: r for r in runs}
    failed_by_head = {r["head_sha"]: r for r in d["failed_runs"]}
    tl = {int(k): v for k, v in d["pr_timelines"].items()}
    files = {int(k): v for k, v in d["pr_files"].items()}
    lines, cases = [], []

    def ahead(run):
        pr, base = BR.match(run["head_branch"]).groups()
        chain, b = [], base
        while b in by_head:
            x = by_head[b]
            xp, xb = BR.match(x["head_branch"]).groups()
            if x["updated_at"] > run["created_at"]:  # still in flight when this run started => in the group
                chain.append((int(xp), x["conclusion"], x["head_sha"]))
            else:
                break
            b = xb
        return chain

    for n in sorted(tl):
        t = tl[n]
        events = [it for it in t["timeline"] if it["__typename"] in ("AddedToMergeQueueEvent", "RemovedFromMergeQueueEvent")]
        lines.append(f"\n######## PR #{n} {t['title'][:100]!r} state={t['state']} files={t['changedFiles']} "
                     f"+{t['additions']}/-{t['deletions']} final_head={t['headRefOid'][:10]}")
        lines.append("  files: " + ", ".join((files.get(n) or [])[:12]) + (" ..." if len(files.get(n) or []) > 12 else ""))
        for i, ev in enumerate(events):
            if ev["__typename"] != "RemovedFromMergeQueueEvent":
                continue
            if not (START <= ev["createdAt"] < END):
                continue
            add = next((e for e in reversed(events[:i]) if e["__typename"] == "AddedToMergeQueueEvent"), None)
            nxt = next((e for e in events[i + 1:] if e["__typename"] == "AddedToMergeQueueEvent"), None)
            mg = (ev.get("beforeCommit") or {}).get("oid")
            run = failed_by_head.get(mg) or by_head.get(mg)
            lines.append(f"  -- removal {ev['createdAt']} reason={ev['reason']} group_head={str(mg)[:10]} "
                         f"added={add and add['createdAt']} by={add and (add.get('enqueuer') or {}).get('login')} "
                         f"next_add={nxt and nxt['createdAt']} by={nxt and (nxt.get('enqueuer') or {}).get('login')}")
            if ev["reason"] != "failed_checks":
                continue
            case = OrderedDict(repo=d["repo"], pr=n, removed_at=ev["createdAt"], group_head=mg,
                               run_id=run and run["id"], run_conclusion=run and run["conclusion"])
            pr_head = None
            if run:
                fr = failed_by_head.get(mg)
                if fr and len(fr["commit"]["parents"]) == 2:
                    pr_head = fr["commit"]["parents"][1]
                ch = ahead(run)
                case["ahead_in_flight"] = [(p, c) for p, c, _ in ch]
                lines.append(f"     run {run['id']} {run['conclusion']} {run['created_at']}..{run['updated_at']} "
                             f"in-flight ahead: {[(p, c) for p, c, _ in ch]}")
                for p, _, _ in ch:
                    ov = sorted(set(files.get(n) or []) & set(files.get(p) or [])) if p in files else None
                    lines.append(f"        ahead #{p} file overlap with #{n}: {ov}")
                if fr:
                    for j in fr["jobs"]:
                        if j["conclusion"] in ("failure", "cancelled", "timed_out"):
                            lines.append(f"     job [{j['conclusion']}] {j['name']} steps={j['failed_steps']}")
                            seen = set()
                            for h in (j.get("log_hits") or []):
                                k = re.sub(r"\d+", "#", h)[:120]
                                if k in seen or "Process completed with exit code" in h:
                                    continue
                                seen.add(k)
                                lines.append(f"        | {h[:240]}")
                                if len(seen) >= 14:
                                    break
            if pr_head is None and add:
                pr_head = head_at(t["timeline"], add["createdAt"])
            later_head = head_at(t["timeline"], nxt["createdAt"]) if nxt else None
            ch2 = changes_between(t["timeline"], ev["createdAt"], nxt["createdAt"] if nxt else "9999")
            case.update(pr_head_at_attempt=pr_head, pr_head_at_next_add=later_head,
                        pr_changed_before_readd=bool(ch2), final_head=t["headRefOid"],
                        merged=t["state"] == "MERGED")
            lines.append(f"     pr_head@attempt={str(pr_head)[:10]} pr_head@next_add={str(later_head)[:10]} "
                         f"changes before re-add: {ch2}")
            for it in t["timeline"]:
                if it["__typename"] in ("IssueComment", "PullRequestReview") and \
                        ev["createdAt"] <= it["createdAt"] <= (nxt["createdAt"] if nxt else "9999") and (it.get("body") or "").strip():
                    lines.append(f"     comment {it['createdAt']} {(it.get('author') or {}).get('login')}: "
                                 + it["body"][:600].replace("\n", " ⏎ "))
                if it["__typename"] == "CrossReferencedEvent" and ev["createdAt"] <= it["createdAt"] <= (nxt["createdAt"] if nxt else "9999"):
                    lines.append(f"     xref {it['createdAt']} {it.get('source')}")
            cases.append(case)
    # failed runs whose PR had no failed_checks removal (e.g. runs behind a failing entry)
    removal_heads = {c["group_head"] for c in cases}
    lines.append("\n######## failed/cancelled runs not tied to a failed_checks removal")
    for r in sorted(d["failed_runs"], key=lambda r: r["created_at"]):
        if r["head_sha"] in removal_heads or not (START <= r["created_at"] < END):
            continue
        pr = int(BR.match(r["head_branch"]).group(1))
        ev = [e for e in tl.get(pr, {"timeline": []})["timeline"] if e["__typename"] == "RemovedFromMergeQueueEvent"
              and (e.get("beforeCommit") or {}).get("oid") == r["head_sha"]]
        lines.append(f"  run {r['id']} PR #{pr} {r['conclusion']} attempt={r['run_attempt']} {r['created_at']}..{r['updated_at']} "
                     f"ahead={[(p, c) for p, c, _ in ahead(r)]} removal_for_this_head={[(e['createdAt'], e['reason']) for e in ev]} "
                     f"failed_jobs={[j['name'] for j in r['jobs'] if j['conclusion'] == 'failure']}")
    (OUT / f"cases_{stem}.txt").write_text("\n".join(lines))
    (OUT / f"cases_{stem}.json").write_text(json.dumps(cases, indent=1))
    print(stem, len(cases), "failed_checks cases")


if __name__ == "__main__":
    for s in sys.argv[1:] or ("TypeScript", "cargo"):
        main(s)
