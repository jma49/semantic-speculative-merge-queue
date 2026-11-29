"""Build the annotation packet, the empty label sheet and the provisional automated pre-labels.

Outputs (annotation/calibration/):
  packet.html             self-contained evidence packet for all records (no pre-labels shown)
  packet_md/<stem>.md     the same evidence as Markdown, one file per repository
  label_sheet.csv/.json   one row per failed_checks removal, human columns empty
  records.json.gz         the judgement-free feature records behind the packet (reference; estimate.py recomputes)
  denominators.json       per-repository denominators (queued PRs, removals by reason, runs, pairs)
  prelabels_auto.json     PROVISIONAL decision-tree output; an aid for Phase-2 adjudication only, never sealed

Usage: python3 eval/calibration/build_packet.py [repo ...]
"""
from __future__ import annotations

import csv
import html
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.calibration import features as F, rules  # noqa: E402
from eval.calibration.gh import det_gzip  # noqa: E402
from eval.calibration.common import ANNOT, CLASSES, PROTOCOL, PROTOCOL_PATH, repos, sha256_file, stem  # noqa: E402

HUMAN = ["annotator_A_class", "annotator_A_partner", "annotator_A_node", "annotator_A_notes",
         "annotator_B_class", "annotator_B_partner", "annotator_B_node", "annotator_B_notes",
         "adjudicated_class", "adjudicated_partner", "adjudicated_partner_kind", "adjudication_notes"]
FIXED = ["record_id", "repo", "pr", "removed_at", "base_branch", "in_q_population", "group_head", "pr_url", "run_urls"]
SHOW_LINES = 120
SHOW_JOBS = 6
SHOW_CANDS = 60


def collect(targets):
    out, dens = [], {}
    for repo in targets:
        D = F.load_repo(repo)
        if any(D[k] is None for k in ("prs", "runs", "logs", "admitted", "landings", "evidence")):
            print(f"[{repo}] incomplete data; skipped", flush=True)
            continue
        dens[repo] = F.denominators(D)
        ctx = F.context(D)
        for rec in sorted(D["evidence"]["records"], key=lambda r: (r["removed_at"], r["pr"])):
            feat = F.record_features(D, rec, ctx)
            feat["record_id"] = F.record_id(rec)
            a1 = rules.classify(F.record_features(D, rec, ctx, variant="amendment1"))
            feat["_prelabel_amendment1"] = {k: a1[k] for k in ("class", "node", "partner", "partner_kind", "rationale")}
            feat["raw"] = {k: rec.get(k) for k in ("added_at", "removal_actor", "group_base", "pr_head_at_attempt",
                                                     "in_flight_ahead", "compare", "follow_up", "follow_up_total",
                                                     "head_at_next_event", "later_events", "final", "comments", "xrefs",
                                                     "next_event", "run_ids", "group_commit")}
            out.append(feat)
    return out, dens


def esc(s):
    return html.escape("" if s is None else str(s))


def matched(feat, c):
    if c.get("files") is None:
        return None
    return sorted(set(rules.files_hit(c["files"], feat["artefacts"])) | (set(c["files"]) & set(feat["fix_files"])))


def md_record(i, f):
    r, L = f["raw"], []
    repo = f["repo"]
    L.append(f"### {i}. `{f['record_id']}`")
    if not f["in_q_population"]:
        L.append(f"- **base `{f['base_branch']}` is not the default branch: outside the q population (Sec. 3); candidate "
                 f"partners below are default-branch landings only, so the partner evidence is partial**")
    L.append(f"- PR: https://github.com/{repo}/pull/{f['pr']} · removed {f['removed_at']} by {r['removal_actor']} · "
             f"admitted {r['added_at']} · group head `{(f['group_head'] or '')[:12]}` · base `{(r['group_base'] or '')[:12]}`")
    L.append(f"- PR files ({len(f['pr_files'])}): " + ", ".join(f"`{x}`" for x in f["pr_files"][:25]) +
             (" …" if len(f["pr_files"]) > 25 else ""))
    L.append(f"- head at attempt `{(r['pr_head_at_attempt'] or '')[:12]}` ({f['head_source']}); t_ci {f['t_ci']}"
             f"{' (fallback: PR creation)' if f['t_ci_fallback'] else ''}; head at next event "
             f"`{(r['head_at_next_event'] or '-')[:12]}`; next event {r['next_event']}")
    L.append("- later attempts: " + ("; ".join(f"{t['added']} head `{(t['head'] or '-')[:10]}` → {t['outcome']}"
                                             for t in f["later_attempts"][:12]) or "none"))
    L.append(f"- final: {r['final']['state']} head `{(r['final']['head'] or '')[:12]}` merged {r['final']['merged_at']}")
    L.append(f"- facts: runs found {f['runs_found']}; bad run conclusions {f['bad_run_conclusions']}; same head later "
             f"merged {f['same_head_later_passed']}; same-head reproduction {f['reproduced_same_head']}; head changed "
             f"before next {f['head_changed_before_next']}; re-admitted {f['readmitted']}; docs-only "
             f"{rules.docs_only(f['pr_files'])}; own CI vs failing jobs: {rules.own_ci_status(f)}")
    L.append(f"- error-named artefacts: " + (", ".join(f"`{a}`" for a in f["artefacts"][:30]) or "none"))
    L.append(f"- base delta to merge commit: " + ("n/a" if f["base_delta_files"] is None else
                                                  f"{len(f['base_delta_files'])} files"))
    L.append("#### Failing jobs")
    for j in f["failing_jobs"][:SHOW_JOBS]:
        L.append(f"- **{j['workflow']} / {j['name']}** [{j['conclusion']}, attempt {j['attempt']}] failed steps "
                 f"{j['failed_steps']} · log HTTP {j['log_status']} · {j['url']}")
        for a in j["annotations"][:8]:
            L.append(f"  - annotation {a.get('annotation_level')} `{a.get('path')}`:{a.get('start_line')} "
                     f"{(a.get('message') or '')[:300]}")
        if j["excerpt"]:
            L.append("```text")
            L.extend(x.replace("```", "ʼʼʼ") for x in j["excerpt"][:SHOW_LINES])
            L.append("```")
    if len(f["failing_jobs"]) > SHOW_JOBS:
        L.append(f"- … {len(f['failing_jobs']) - SHOW_JOBS} more failing jobs: " +
                 ", ".join(sorted({j['name'] for j in f['failing_jobs'][SHOW_JOBS:]})))
    L.append("#### Own CI on the attempted head (check runs)")
    L.append(", ".join(f"{c['name']}={c['conclusion']}" for c in f["own_ci"][:80]) or "none")
    L.append("#### Concurrent same-signature failures (±24 h, other PRs)")
    L.append(", ".join(f"#{c['pr']}{' (unrelated files)' if c['unrelated'] else ''}: {c['signature']}"
                       for c in f["concurrent_same_signature"][:15]) or "none")
    L.append("#### Follow-up commits (removal → next admission/merge)")
    for c in r["follow_up"]:
        L.append(f"- {c['at']} {c['kind']} `{c['oid'][:10]}` parents={len(c['parents'])} {c['headline']} — files: " +
                 ", ".join(f"`{x}`" for x in c["files"][:15]) + (" …" if len(c["files"]) > 15 else ""))
    if not r["follow_up"]:
        L.append("none")
    L.append("#### Later queue events")
    L.append("; ".join(f"{x['type']} {x['at']}" + (f" {x.get('reason')}" if x.get("reason") else "") +
                       (f" head `{(x.get('head') or '')[:10]}`" if x["type"] == "added" else "")
                       for x in r["later_events"][:20]) or "none")
    L.append("#### Comments (removal → next admission or +7 d)")
    for c in r["comments"][:20]:
        L.append(f"- {c['at']} **{c['author']}** ({c['association']}): " + c["body"].replace("\n", " ⏎ ")[:800])
    if not r["comments"]:
        L.append("none")
    cmp = r.get("compare") or {}
    L.append(f"#### Base since merge base (compare head…group base): ahead_by {cmp.get('ahead_by')}, "
             f"{len(cmp.get('files') or [])} files{' (truncated at 300)' if cmp.get('files_truncated') else ''}")
    hits = rules.files_hit(cmp.get("files") or [], f["artefacts"])
    L.append("artefact matches in base files: " + (", ".join(f"`{x}`" for x in hits) or "none"))
    L.append(f"#### Candidate partners ({len(f['candidates'])}: landed in (t_ci, group creation] + in flight ahead)")
    cands = sorted(f["candidates"], key=lambda c: (not matched(f, c), c.get("landed_at") or ""))
    for c in cands[:SHOW_CANDS]:
        m = matched(f, c)
        L.append(f"- #{c['pr']} [{c['kind']}] {c.get('landed_at') or ''} {c.get('msg') or ''}"[:220] +
                 (" — files unknown" if m is None else (" — **matches: " + ", ".join(f"`{x}`" for x in m[:6]) + "**"
                                                         if m else f" — {len(c['files'])} files, no match")))
    if len(cands) > SHOW_CANDS:
        L.append(f"- … {len(cands) - SHOW_CANDS} more candidates without file matches")
    L.append("")
    return "\n".join(L)


def guide_md():
    dt = PROTOCOL["decision_tree"]
    L = ["# Annotation guide: merge-queue failed_checks removals",
         "",
         "Derived from the pre-registered decision tree (`docs/preregistration/conflict_calibration.md` §5; frozen JSON "
         "`docs/preregistration/conflict_calibration_protocol.json`). Label every row of `label_sheet.csv`.",
         "",
         "**Before Phase 1:** the authors record a decision on the proposed Amendment 1 "
         "(`docs/preregistration/conflict_calibration_amendment1_proposal.md`: fail-fast cancelled siblings, bare HTTP "
         "status numbers, log context lines, aggregator signatures) in its decision table. Apply the frozen "
         "definitions unless an item was adopted there, and state which version you applied in the notes.",
         "",
         "**Phase 1 (independent):** do not open `prelabels_auto.json` and do not discuss records with the other "
         "annotator. Fill `annotator_X_class` (one of: " + ", ".join(f"`{c}`" for c in CLASSES) + "), "
         "`annotator_X_partner` (PR number, `unidentified`, or `none`), `annotator_X_node` (N0–N7: the first node "
         "that holds) and `annotator_X_notes` (cite the evidence line, comment or file that decided the node).",
         "",
         "**Phase 2 (adjudication, joint):** for rows where the classes differ, review together; the automated "
         "pre-label may now be consulted. Fill `adjudicated_class`, `adjudicated_partner`, `adjudicated_partner_kind` "
         "(`landed`, `in_flight`, `unidentified`, or empty) and `adjudication_notes`. Unresolved → `unknown`. Rows "
         "where A and B agree are copied unchanged.",
         "",
         "## Apply the nodes in order; the first that holds decides",
         ""]
    for n in dt["order"]:
        L.append(f"- **{n.split('_')[0]}** ({n.split('_', 1)[1].replace('_', ' ')}): {dt[n]}")
    L += ["",
          "## Reading the evidence",
          "",
          "- *Signature* = workflow / job / first failed step. *Error-named artefacts* = file paths in log excerpts and "
          "annotations (listed per record). *Fix files* = files of non-merge follow-up commits.",
          "- Judgement is allowed where the mechanical facts miss something: a test name in the log that maps to a "
          "partner's change, a maintainer comment saying \"flaky\" or \"needs a merge from main\", a failure caused by a "
          "toolchain release. Cite it in the notes. Do not use any knowledge of later simulator results.",
          "- `infra_flake` covers infrastructure failures and non-reproducible test failures; `base_env` covers a broken "
          "base or environment that fails unrelated PRs; `own_defect` is a bug in the PR alone; `interaction_landed` "
          "needs both a passing own CI and a combination effect with a landed (or in-flight) PR.",
          "- Regexes (frozen):", ""]
    for k in ("infra", "setup_step", "aggregator_job", "docs_file", "docs_job", "test_or_expectation_file",
              "stale_comment"):
        L.append(f"  - `{k}`: `{PROTOCOL['regex'][k]}`")
    L += ["", "Estimated effort: about 3 minutes per record per annotator.", ""]
    return "\n".join(L)


CSS = """body{font:14px/1.45 system-ui,sans-serif;margin:0 auto;max-width:1100px;padding:16px;color:#1b1b1b;background:#fff}
h1{font-size:22px}h2{margin-top:32px;border-bottom:2px solid #ccc}h3{margin-top:28px;background:#f2f4f7;padding:6px}
pre{background:#f7f7f7;border:1px solid #ddd;padding:6px;overflow-x:auto;font-size:12px;max-height:420px}
code{font-size:12px;background:#f3f3f3;padding:0 2px}.m{color:#a33;font-weight:600}.k{color:#555}
table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:2px 6px;font-size:12px}
@media (prefers-color-scheme:dark){body{background:#151515;color:#e6e6e6}h3{background:#232a33}pre,code{background:#222;border-color:#444}.k{color:#aaa}td,th{border-color:#444}}"""


def html_packet(recs, dens):
    md = []
    by_repo = {}
    for r in recs:
        by_repo.setdefault(r["repo"], []).append(r)
    parts = [f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width'>"
             f"<title>Calibration annotation packet</title><style>{CSS}</style></head><body>",
             "<h1>Merge-queue failed_checks removals: annotation packet</h1>",
             f"<p class='k'>Protocol <code>{esc(PROTOCOL['protocol_id'])}</code> (sha256 "
             f"<code>{sha256_file(PROTOCOL_PATH)[:16]}</code>). Evidence only: automated pre-labels are not shown here. "
             f"Log excerpts are untrusted text from public CI logs.</p>",
             "<table><tr><th>repository</th><th>records</th><th>queued PRs</th><th>failed_checks removals</th>"
             "<th>merge-group runs</th><th>failed_checks, other bases</th></tr>"]
    for repo, d in dens.items():
        parts.append(f"<tr><td><a href='#{esc(stem(repo))}'>{esc(repo)}</a></td><td>{len(by_repo.get(repo, []))}</td>"
                     f"<td>{d['queued_prs']}</td><td>{d['failed_checks_removals']}</td><td>{d['merge_group_runs']}</td>"
                     f"<td>{d['failed_checks_removals_other_bases']}</td></tr>")
    parts.append("</table>")
    i = 0
    for repo, rs in by_repo.items():
        parts.append(f"<h2 id='{esc(stem(repo))}'>{esc(repo)}</h2>")
        for f in rs:
            i += 1
            f["seq"] = i
            text = md_record(i, f)
            md.append((repo, text))
            parts.append(md_to_html(text))
    parts.append("</body></html>")
    return "\n".join(parts), md


def md_to_html(text):
    """Tiny renderer for the packet's own Markdown subset (headings, bullets, fenced code, `code`, **bold**)."""
    import re
    out, code = [], None
    for line in text.split("\n"):
        if line.startswith("```"):
            if code is None:
                code = []
            else:
                out.append("<pre>" + esc("\n".join(code)) + "</pre>")
                code = None
            continue
        if code is not None:
            code.append(line)
            continue
        h = esc(line)
        h = re.sub(r"\*\*(.+?)\*\*", r"<span class='m'>\1</span>", h)
        h = re.sub(r"`([^`]+)`", r"<code>\1</code>", h)
        h = re.sub(r"(https://github\.com/[^\s<]+)", r"<a href='\1'>\1</a>", h)
        if line.startswith("### "):
            out.append(f"<h3>{h[4:]}</h3>")
        elif line.startswith("#### "):
            out.append(f"<h4>{h[5:]}</h4>")
        elif line.startswith("  - "):
            out.append(f"<div style='margin-left:28px'>• {h[4:]}</div>")
        elif line.startswith("- "):
            out.append(f"<div>• {h[2:]}</div>")
        elif line:
            out.append(f"<div>{h}</div>")
    return "\n".join(out)


def main():
    targets = sys.argv[1:] or repos()
    recs, dens = collect(targets)
    ANNOT.mkdir(parents=True, exist_ok=True)
    page, md = html_packet(recs, dens)
    (ANNOT / "packet.html").write_text(page)
    mdd = ANNOT / "packet_md"
    mdd.mkdir(exist_ok=True)
    for repo in dens:
        body = "\n".join(t for r, t in md if r == repo)
        (mdd / f"{stem(repo)}.md").write_text(f"# {repo}: annotation packet\n\nEvidence only; no pre-labels.\n\n{body}\n")
    rows = []
    for f in recs:
        rows.append({"record_id": f["record_id"], "repo": f["repo"], "pr": f["pr"], "removed_at": f["removed_at"],
                     "base_branch": f["base_branch"], "in_q_population": "yes" if f["in_q_population"] else "no",
                     "group_head": f["group_head"] or "", "pr_url": f"https://github.com/{f['repo']}/pull/{f['pr']}",
                     "run_urls": " ".join(f"https://github.com/{f['repo']}/actions/runs/{x}" for x in f["raw"]["run_ids"]),
                     **{h: "" for h in HUMAN}})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIXED + HUMAN, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    (ANNOT / "label_sheet.csv").write_text(buf.getvalue())
    (ANNOT / "label_sheet.json").write_text(json.dumps({"columns": FIXED + HUMAN, "classes": list(CLASSES),
                                                        "rows": rows}, indent=1) + "\n")
    (ANNOT / "guide.md").write_text(guide_md())
    slim = [{k: v for k, v in f.items() if k not in ("seq", "_prelabel_amendment1")} for f in recs]
    (ANNOT / "records.json.gz").write_bytes(det_gzip(json.dumps(slim, sort_keys=True, separators=(",", ":")).encode()))
    if (ANNOT / "records.json").exists():
        (ANNOT / "records.json").unlink()
    (ANNOT / "denominators.json").write_text(json.dumps(dens, indent=1, sort_keys=True) + "\n")
    pre = {"PROVISIONAL": "Automated mechanical application of the pre-registered decision tree. NOT FINAL. An aid for "
                          "Phase-2 adjudication only; must not be shown during Phase 1 and must never enter a sealed "
                          "result (eval/calibration/estimate.py uses it only with --provisional, outside runs/).",
           "protocol_sha256": sha256_file(PROTOCOL_PATH),
           "fields": "class/node/partner/partner_kind/rationale/trace apply the frozen tree literally. amendment1_variant "
                     "applies the PROPOSED, NOT ADOPTED Amendment 1 (docs/preregistration/"
                     "conflict_calibration_amendment1_proposal.md), drafted after the first records were seen.",
           "labels": {}}
    for f in recs:
        c = rules.classify(f)
        pre["labels"][f["record_id"]] = {**{k: c[k] for k in ("class", "node", "partner", "partner_kind", "rationale",
                                                              "trace")},
                                         "amendment1_variant": f["_prelabel_amendment1"]}
    (ANNOT / "prelabels_auto.json").write_text(json.dumps(pre, indent=1, sort_keys=True) + "\n")
    from collections import Counter
    print("records", len(recs), "pre-label classes (PROVISIONAL, literal)",
          dict(Counter(v["class"] for v in pre["labels"].values())), "amendment-1 variant",
          dict(Counter(v["amendment1_variant"]["class"] for v in pre["labels"].values())))


if __name__ == "__main__":
    main()
