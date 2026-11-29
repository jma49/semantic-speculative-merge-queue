"""Mechanical application of the pre-registered decision tree (docs/preregistration/conflict_calibration.md, Sec. 5).

Input is one feature record (built by eval/calibration/build_packet.py from the stored evidence); output is a
provisional pre-label with the deciding node, the node trace and a one-line rationale. The output is an annotation
aid only: it is written to annotation/calibration/prelabels_auto.json and never enters a sealed result.

All functions are pure so that tests/test_calibration.py can exercise every node.
"""
from __future__ import annotations

import posixpath
import re
from typing import Dict, Iterable, List, Optional, Sequence, Set

from eval.calibration.common import PROTOCOL, RX

GENERIC = set(PROTOCOL["matching"]["generic_basenames"])
# Amendment-1 proposal A2 (NOT adopted; see docs/preregistration/conflict_calibration_amendment1_proposal.md):
# bare HTTP status numbers count as infra only with an HTTP/status context.
RX_A2 = re.compile(PROTOCOL["regex"]["infra"].replace(
    "|\\b429\\b|", "|(HTTP|status( code)?|error|code)\\W{0,3}429\\b|").replace(
    "\\b50[234]\\b (Bad Gateway|Service Unavailable|Gateway Time-?out)",
    "(HTTP|status( code)?|error)\\W{0,3}50[234]\\b"), re.I | re.M)
PREFIXES = PROTOCOL["matching"]["strip_prefixes"]


# ------------------------------------------------------------------ text features
def normalize_path(p: str, repo_name: str = "") -> str:
    p = p.replace("\\", "/").strip().strip("'\"`()[]{}<>,;:")
    if not p.startswith("/") and re.match(r"(home|Users|__w|github|checkout|workspace)/", p):
        p = "/" + p  # the path regex drops the leading slash of absolute runner paths
    for rx in PREFIXES:
        p = re.sub(rx.replace("{name}", re.escape(repo_name)), "", p, flags=re.I)
    while p.startswith("./"):
        p = p[2:]
    p = p.lstrip("/")
    if "/../" in "/" + p or "/./" in "/" + p:
        p = posixpath.normpath(p)
        while p.startswith("../"):
            p = p[3:]
    return p


def artefacts(lines: Iterable[str], annotation_paths: Iterable[str] = (), repo_name: str = "") -> List[str]:
    """Error-named artefacts: file paths named in the log excerpt or annotations (normalized, sorted, unique)."""
    out: Set[str] = set()
    for line in lines:
        text = re.sub(r"[A-Za-z][\w+.-]*://\S+", " ", (line or "").replace("\\", "/"))  # drop URLs
        for m in RX["artefact_path"].finditer(text):
            p = normalize_path(m.group(0), repo_name)
            if p and not p.startswith(("http", "www.")) and "://" not in p:
                out.add(p)
    for p in annotation_paths:
        if p and p != ".github":
            out.add(normalize_path(p, repo_name))
    return sorted(x for x in out if x)


def path_match(artefact: str, file: str) -> bool:
    """Exact match, or suffix match at a '/' boundary; a bare file name matches only if it is not generic."""
    if not artefact or not file:
        return False
    if artefact == file:
        return True
    if "/" in artefact:
        return file.endswith("/" + artefact) or artefact.endswith("/" + file)
    base = file.rpartition("/")[2]
    return base == artefact and artefact not in GENERIC


def files_hit(files: Iterable[str], arts: Sequence[str]) -> List[str]:
    return sorted({f for f in files for a in arts if path_match(a, f)})


def _infra_rx(job: Dict):
    return RX_A2 if job.get("_variant") == "amendment1" else RX["infra"]


def is_infra_job(job: Dict) -> bool:
    if job.get("conclusion") == "cancelled":
        return True
    step = job.get("first_failed_step") or ""
    if step and RX["setup_step"].match(step):
        return True
    text = "\n".join(job.get("excerpt") or []) + "\n" + "\n".join(a.get("message") or "" for a in job.get("annotations") or [])
    return bool(_infra_rx(job).search(text))


def is_aggregator(job: Dict) -> bool:
    return bool(RX["aggregator_job"].match((job.get("name") or "").strip()))


def signature(job: Dict) -> str:
    return " | ".join([job.get("workflow") or "", job.get("name") or "", job.get("first_failed_step") or job.get("conclusion") or ""])


def docs_only(files: Sequence[str]) -> bool:
    return bool(files) and all(RX["docs_file"].search(f) for f in files)


def is_test_file(f: str) -> bool:
    return bool(RX["test_or_expectation_file"].search(f))


# ------------------------------------------------------------------ nodes
def n0_no_failing_run(f: Dict) -> Optional[str]:
    if not f["runs_found"]:
        return "no merge_group run for the group head is visible"
    if not f["failing_jobs"] and not f["any_run_bad"]:
        return "no run or job of the group head failed, timed out or was cancelled"
    return None


def n1_infra(f: Dict) -> Optional[str]:
    jobs = f["failing_jobs"]
    if not jobs:  # a run concluded badly without any failing job: cancelled/startup failure
        return "run concluded %s with no failing job" % ",".join(f["bad_run_conclusions"]) if f["any_run_bad"] else None
    real = [j for j in jobs if not is_aggregator(j)]
    if not real:
        return "only aggregator job(s) failed: " + ", ".join(sorted({j["name"] for j in jobs}))
    if all(is_infra_job(j) for j in real):
        why = []
        for j in real:
            if j.get("conclusion") == "cancelled":
                why.append(f"{j['name']}: cancelled")
            elif j.get("first_failed_step") and RX["setup_step"].match(j["first_failed_step"]):
                why.append(f"{j['name']}: setup step '{j['first_failed_step']}'")
            else:
                text = "\n".join(j.get("excerpt") or []) + "\n" + "\n".join(a.get("message") or "" for a in j.get("annotations") or [])
                m = _infra_rx(j).search(text)
                why.append(f"{j['name']}: '{m.group(0)}'" if m else j["name"])
        return "infra signature in every failing job (" + "; ".join(sorted(set(why)))[:300] + ")"
    return None


def n2_docs_only(f: Dict) -> Optional[str]:
    if docs_only(f["pr_files"]) and not any(RX["docs_job"].search(j["name"] or "") for j in f["failing_jobs"]):
        return "PR changes only documentation files and a non-documentation job failed"
    return None


def n3_concurrent(f: Dict) -> Optional[str]:
    if f["head_changed_before_next"]:
        return None
    unrelated = [c for c in f["concurrent_same_signature"] if c["unrelated"]]
    if unrelated:
        c = unrelated[0]
        return (f"same signature '{c['signature']}' failed within 24 h in the merge group of unrelated PR #{c['pr']}"
                f" ({len(unrelated)} unrelated PR(s)); PR head unchanged")
    return None


def n4_non_reproduction(f: Dict) -> Optional[str]:
    if f["reproduced_same_head"]:
        return None
    if f["same_head_later_passed"]:
        if f["artefacts"] and f["base_delta_files"] is None:
            return None  # cannot check the base delta: leave to later nodes / humans
        hit = files_hit(f["base_delta_files"] or [], f["artefacts"])
        if not hit:
            return "same PR head later passed; no intervening base change touched an error-named artefact"
        return None
    if f["same_head_attempt_signatures"] and len(f["same_head_attempt_signatures"]) >= 2:
        sets = [set(s) for s in f["same_head_attempt_signatures"]]
        if all(a.isdisjoint(b) for i, a in enumerate(sets) for b in sets[i + 1:]):
            return "repeated attempts with the same head failed with disjoint signatures"
    return None


def own_ci_status(f: Dict) -> str:
    """'pass' if no failing job name failed on own CI, 'fail' if a same-named job failed (and none passed)."""
    names = {j["name"] for j in f["failing_jobs"] if not is_aggregator(j)}
    status = "pass"
    for n in names:
        rows = [c for c in f["own_ci"] if c["name"] == n]
        if rows and not any(c["conclusion"] == "success" for c in rows) and \
                any(c["conclusion"] in ("failure", "timed_out") for c in rows):
            status = "fail"
    return status


def partner(f: Dict):
    """Return (partner, kind, evidence) per node N5(iii) or None."""
    arts, fix = f["artefacts"], set(f["fix_files"])
    best = None
    for c in f["candidates"]:
        if c.get("files") is None:
            continue
        hit = set(files_hit(c["files"], arts)) | (set(c["files"]) & fix)
        if hit:
            key = (-len(hit), c.get("landed_at") or "", c["pr"] or 0)
            if best is None or key < best[0]:
                best = (key, c, sorted(hit))
    if best:
        c = best[1]
        return c["pr"], c["kind"], "touched " + ", ".join(best[2][:4]) + (" ..." if len(best[2]) > 4 else "")
    base_hit = files_hit(f["compare_files"] or [], arts)
    if base_hit:
        return None, "unidentified", "base files since merge base touched " + ", ".join(base_hit[:4])
    if f["stale_resolution"] and f["stale_comment"]:
        return None, "unidentified", "merge/rebase follow-up and comment: '" + f["stale_comment"][:80] + "'"
    return False


def n5_interaction(f: Dict):
    if own_ci_status(f) == "fail":
        return None
    deterministic = f["reproduced_same_head"] or f["head_changed_before_next"] or not f["readmitted"]
    if not deterministic:
        return None
    p = partner(f)
    if not p:
        return None
    pr, kind, ev = p
    who = f"#{pr}" if pr else "unidentified partner"
    det = ("reproduced with same head" if f["reproduced_same_head"] else
           "PR changed before re-entry" if f["head_changed_before_next"] else "not re-admitted")
    return {"partner": pr, "partner_kind": kind,
            "why": f"own CI passed; {det}; {who} ({kind}) {ev}"}


def n6_own_defect(f: Dict) -> Optional[str]:
    if own_ci_status(f) == "fail":
        return "a same-named job failed on the PR's own CI"
    if f["head_changed_before_next"] and any(not is_test_file(x) for x in f["fix_files"]):
        return "PR changed before re-entry with non-test source changes and no partner"
    return None


def classify(f: Dict) -> Dict:
    trace = []

    def done(cls, node, why, partner_=None, kind=None):
        return {"class": cls, "node": node, "rationale": why, "partner": partner_, "partner_kind": kind,
                "trace": trace}

    if f.get("variant") == "amendment1":
        f = dict(f, failing_jobs=[dict(j, _variant="amendment1") for j in f["failing_jobs"]])
    r = n0_no_failing_run(f)
    trace.append(["N0", bool(r)])
    if r:
        return done("unknown", "N0", r)
    r = n1_infra(f)
    trace.append(["N1", bool(r)])
    if r:
        return done("infra_flake", "N1", r)
    r = n2_docs_only(f)
    trace.append(["N2", bool(r)])
    if r:
        return done("base_env", "N2", r)
    r = n3_concurrent(f)
    trace.append(["N3", bool(r)])
    if r:
        return done("base_env", "N3", r)
    r = n4_non_reproduction(f)
    trace.append(["N4", bool(r)])
    if r:
        return done("infra_flake", "N4", r)
    r5 = n5_interaction(f)
    trace.append(["N5", bool(r5)])
    if r5:
        return done("interaction_landed", "N5", r5["why"], r5["partner"], r5["partner_kind"])
    r = n6_own_defect(f)
    trace.append(["N6", bool(r)])
    if r:
        return done("own_defect", "N6", r)
    trace.append(["N7", True])
    return done("unknown", "N7", "no rule matched")
