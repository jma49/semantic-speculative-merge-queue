"""Estimator and sealing harness for the pre-registered interaction-rate calibration (protocol conflict_calibration_v1).

Given a completed label sheet (annotation/calibration/label_sheet.csv with both annotators' Phase-1 labels and the
adjudicated labels), computes every pre-registered quantity (docs/preregistration/conflict_calibration.md, Sec. 7)
and Cohen's kappa, and seals runs/calibration_v1/ with manifest.json, summary.json and the label sheet.

  python3 eval/calibration/estimate.py                       # seal; refuses if any human label column is empty
  python3 eval/calibration/estimate.py --provisional [--out DIR]
        # preview only: uses annotation/calibration/prelabels_auto.json as labels, writes to DIR (default: a
        # scratch directory under the system temp dir), never under runs/, and marks every output PROVISIONAL.

Denominators are recomputed from data/calibration/ (not from derived files); record ids in the label sheet must
equal the records recomputed from the data.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.calibration import elig, features as F, stats  # noqa: E402
from eval.calibration.common import (ANNOT, CLASSES, DATA, PROTOCOL, PROTOCOL_PATH, repos, sha256_file,  # noqa: E402
                                     stem)

RUN_ID = "calibration_v1"
RUN_DIR = ROOT / "runs" / RUN_ID
HUMAN_REQUIRED = PROTOCOL["sealing"]["refuse_if_human_columns_empty"]
SEED = 20261128
DRAWS = 2000
HARNESS = ["eval/calibration/estimate.py", "eval/calibration/stats.py", "eval/calibration/features.py",
           "eval/calibration/rules.py", "eval/calibration/common.py", "eval/calibration/elig.py",
           "eval/calibration/gh.py", "eval/calibration/fetch_queue.py", "eval/calibration/fetch_traces.py",
           "eval/calibration/build_packet.py", "docs/preregistration/conflict_calibration_protocol.json",
           "docs/preregistration/conflict_calibration.md"]
EXPLORATORY = F.EXPLORATORY


class LabelError(SystemExit):
    pass


# ------------------------------------------------------------------ inputs
def read_sheet(path: Path):
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh))


def check_human(rows):
    empty = [(r["record_id"], c) for r in rows for c in HUMAN_REQUIRED if not (r.get(c) or "").strip()]
    if empty:
        raise LabelError(f"refusing to seal: {len(empty)} empty human label cell(s), e.g. {empty[:3]}. "
                         "Complete Phase 1 (both annotators) and Phase 2 (adjudication) first, or use --provisional.")
    bad = [(r["record_id"], c, r[c]) for r in rows for c in ("annotator_A_class", "annotator_B_class",
                                                             "adjudicated_class") if r[c].strip() not in CLASSES]
    if bad:
        raise LabelError(f"invalid class value(s): {bad[:5]}; allowed: {CLASSES}")


def provisional_rows(rows):
    pre = json.loads((ANNOT / "prelabels_auto.json").read_text())["labels"]
    out = []
    for r in rows:
        p = pre[r["record_id"]]
        partner = str(p["partner"]) if p["partner"] else ("unidentified" if p["class"] == "interaction_landed" else "none")
        out.append({**r, "annotator_A_class": p["class"], "annotator_B_class": p["class"],
                    "adjudicated_class": p["class"], "adjudicated_partner": partner,
                    "adjudicated_partner_kind": p["partner_kind"] or "",
                    "annotator_A_partner": partner, "annotator_B_partner": partner})
    return out


def partner_identified(r):
    v = (r.get("adjudicated_partner") or "").strip().lstrip("#")
    return v.isdigit()


# ------------------------------------------------------------------ estimators
def repo_block(repo, D, rows, window=None, exclude_fallback=False):
    adm = F.admissions(D)
    if window:
        adm = [a for a in adm if window[0] <= a["added"] < window[1]]
        rows = [r for r in rows if window[0] <= r["removed_at"] < window[1]]
    if exclude_fallback:
        fb_prs = set()
        heads = D["admitted"]["heads"]
        for a in adm:
            h = heads.get(str(a["pr"]))
            if not h or not [u for u in F.head_updates(h["timeline"]) if u[0] <= a["added"]]:
                fb_prs.add(a["pr"])
        adm = [a for a in adm if a["pr"] not in fb_prs]
        rows = [r for r in rows if int(r["pr"]) not in fb_prs]
    queued = {a["pr"] for a in adm}
    N = len(queued)
    outside = [r for r in rows if r.get("in_q_population") == "no"]
    rows = [r for r in rows if r.get("in_q_population") != "no"]
    inter = [r for r in rows if r["adjudicated_class"] == "interaction_landed"]
    k = len({int(r["pr"]) for r in inter if int(r["pr"]) in queued})
    k_id = len({int(r["pr"]) for r in inter if partner_identified(r) and int(r["pr"]) in queued})
    k_up = len({int(r["pr"]) for r in rows if r["adjudicated_class"] in ("interaction_landed", "base_env", "unknown")
                and int(r["pr"]) in queued})
    inflight = [r for r in inter if (r.get("adjudicated_partner_kind") or "") == "in_flight"]
    k_landed = len({int(r["pr"]) for r in inter if (r.get("adjudicated_partner_kind") or "") != "in_flight"
                    and int(r["pr"]) in queued})
    pairs, fb = F.untested_pairs(D, exclude_fallback=exclude_fallback, window=window)
    U = sum(len(v) for v in pairs.values())
    ip = len(F.inflight_pairs(D))
    return {
        "queued_prs": N, "admissions": len(adm), "failed_checks_records": len(rows),
        "records_outside_q_population": len(outside),
        "records_outside_by_class": dict(sorted(Counter(r["adjudicated_class"] for r in outside).items())),
        "records_by_class": dict(sorted(Counter(r["adjudicated_class"] for r in rows).items())),
        "prs_by_class": dict(sorted(Counter(c for _, c in {(int(r["pr"]), r["adjudicated_class"])
                                                          for r in rows}).items())),
        "q": stats.proportion(k, N),
        "q_lower_identified_partner": stats.proportion(k_id, N),
        "q_upper_interaction_base_env_unknown": stats.proportion(k_up, N),
        "q_landed_only": stats.proportion(k_landed, N),
        "per_admission": stats.proportion(len(inter), len(adm)),
        "r_per_untested_pair": stats.pair_rate(k_landed, U),
        "untested_pairs": U, "t_ci_fallback_admissions": fb,
        "in_flight": {"interactions": len({int(r["pr"]) for r in inflight}), "pairs": ip,
                      **({"rate": stats.pair_rate(len({int(r['pr']) for r in inflight}), ip)} if ip else {})},
    }


def pooled(blocks, key="q"):
    ks = [b[key]["k"] for b in blocks.values()]
    ns = [b[key]["n"] for b in blocks.values()]
    return {**stats.proportion(sum(ks), sum(ns)), "heterogeneity": stats.heterogeneity(ks, ns)}


def kappa_block(rows):
    a = [r["annotator_A_class"] for r in rows]
    b = [r["annotator_B_class"] for r in rows]
    bi = lambda xs: ["interaction" if x == "interaction_landed" else "other" for x in xs]  # noqa: E731
    k5 = stats.cohen_kappa(a, b, CLASSES)
    return {"n": len(rows), "raw_agreement": (sum(x == y for x, y in zip(a, b)) / len(rows)) if rows else None,
            "kappa_5class": k5, "kappa_5class_bootstrap": stats.kappa_bootstrap(a, b, CLASSES, DRAWS, SEED),
            "kappa_binary_interaction": stats.cohen_kappa(bi(a), bi(b), ["interaction", "other"]),
            "kappa_binary_bootstrap": stats.kappa_bootstrap(bi(a), bi(b), ["interaction", "other"], DRAWS, SEED),
            "flag_below": PROTOCOL["annotation"]["kappa_flag"],
            "flagged": (k5 is not None and k5 < PROTOCOL["annotation"]["kappa_flag"]),
            "confusion": dict(sorted(Counter(f"{x}|{y}" for x, y in zip(a, b)).items()))}


def mapping(blocks, pooled_q):
    streams = elig.existing_streams()
    for repo in blocks:
        p = DATA / "traces" / f"{stem(repo)}.json"
        if p.exists():
            streams[repo] = elig.calibration_stream(p)
    out = {}
    for name, f in sorted(streams.items()):
        own = name in blocks
        q = blocks[name]["q"] if own else pooled_q
        n = f["stream_prs"]
        row = {"q_source": "own repository" if own else "pooled (transported)", "q": q["rate"], "q_cp95": q["cp95"],
               "stream": f}
        for mode in ("nominal_cone_overlap", "directory_proxy", "uniform"):
            fe = f[mode]
            conv = (lambda x: 2.0 * x / (fe * (n - 1))) if fe > 0 else (lambda x: None)
            row[mode] = {"f_elig": fe, "p_point": conv(q["rate"]) if q["rate"] is not None else None,
                         "p_cp95": [conv(x) for x in q["cp95"]]}
        out[name] = row
    nominal = [out[k]["nominal_cone_overlap"]["p_point"] for k in out if out[k]["nominal_cone_overlap"]["p_point"]]
    grid = PROTOCOL["simulator_sweep"]["semantic_conflict_prob"]
    pooled_nominal = None
    if pooled_q["rate"]:
        fes = [out[k]["nominal_cone_overlap"]["f_elig"] for k in out]
        ns = [out[k]["stream"]["stream_prs"] for k in out]
        pooled_nominal = math.fsum(2.0 * pooled_q["rate"] / (fe * (n - 1)) for fe, n in zip(fes, ns)) / len(fes)
    nearest = (min(grid, key=lambda g: (abs(math.log10(g) - math.log10(pooled_nominal)), g))
               if pooled_nominal else None)
    return {"streams": out, "pooled_q_nominal_p_mean_over_streams": pooled_nominal,
            "grid": grid, "grid_value_nearest_log10": nearest,
            "nominal_p_range_over_streams": [min(nominal), max(nominal)] if nominal else None}


def compute(rows, provisional, targets=None):
    by_repo = defaultdict(list)
    for r in rows:
        by_repo[r["repo"]].append(r)
    blocks, sens_expl, sens_fb, data_hashes, dens = {}, {}, {}, {}, {}
    targets = targets or list(repos())
    for repo in targets:
        D = F.load_repo(repo)
        if any(D[k] is None for k in ("prs", "runs", "logs", "admitted", "landings", "evidence")):
            raise SystemExit(f"{repo}: data/calibration incomplete")
        want = {F.record_id(x) for x in D["evidence"]["records"]}
        have = {r["record_id"] for r in by_repo.get(repo, [])}
        if want != have:
            raise SystemExit(f"{repo}: label sheet records differ from data ({len(want ^ have)} mismatches)")
        default = D["prs"]["meta"]["defaultBranchRef"]["name"]
        bases = {p["number"]: p["baseRefName"] for p in D["prs"]["prs"]}
        for r in by_repo[repo]:  # population membership comes from the data, not from the sheet
            r["in_q_population"] = "yes" if bases.get(int(r["pr"])) == default else "no"
        dens[repo] = F.denominators(D)
        blocks[repo] = repo_block(repo, D, by_repo[repo])
        sens_fb[repo] = repo_block(repo, D, by_repo[repo], exclude_fallback=True)["q"]
        if repo in F.ANCHORS:
            lo, hi = PROTOCOL["window"]["start_inclusive"], PROTOCOL["window"]["end_exclusive"]
            parts = [(lo, EXPLORATORY[0]), (EXPLORATORY[1], hi)]
            sub = [repo_block(repo, D, by_repo[repo], window=w) for w in parts]
            # union of the two windows outside the exploratory sub-window (PR-level counts per part, summed)
            k = sum(s["q"]["k"] for s in sub)
            n = sum(s["q"]["n"] for s in sub)
            sens_expl[repo] = {"note": "admissions and removals outside 2026-10-28..2026-11-26; per-part PR counts "
                                       "summed", "q": stats.proportion(k, n)}
        else:
            sens_expl[repo] = {"q": blocks[repo]["q"], "note": "not an exploratory repository"}
    pq = pooled(blocks, "q")
    summary = {
        "PROVISIONAL": bool(provisional),
        "protocol_id": PROTOCOL["protocol_id"],
        "window": [PROTOCOL["window"]["start_inclusive"], PROTOCOL["window"]["end_exclusive"]],
        "repositories": targets,
        "denominators": dens,
        "per_repository": blocks,
        "pooled": {
            "q": pq,
            "q_lower_identified_partner": pooled(blocks, "q_lower_identified_partner"),
            "q_upper_interaction_base_env_unknown": pooled(blocks, "q_upper_interaction_base_env_unknown"),
            "per_admission": pooled(blocks, "per_admission"),
            "r_per_untested_pair": stats.pair_rate(sum(b["r_per_untested_pair"]["k"] for b in blocks.values()),
                                                   sum(b["untested_pairs"] for b in blocks.values())),
        },
        "agreement": kappa_block(rows),
        "mapping": mapping(blocks, pq),
        "sensitivity": {
            "exclude_exploratory_subwindow": {**sens_expl,
                                              "pooled": stats.proportion(sum(v["q"]["k"] for v in sens_expl.values()),
                                                                         sum(v["q"]["n"] for v in sens_expl.values()))},
            "exclude_t_ci_fallback": {**sens_fb, "pooled": stats.proportion(sum(v["k"] for v in sens_fb.values()),
                                                                            sum(v["n"] for v in sens_fb.values()))},
            "landed_only_partner_kind": pooled(blocks, "q_landed_only"),
        },
        "simulator_sweep_planned": PROTOCOL["simulator_sweep"],
    }
    return summary


# ------------------------------------------------------------------ sealing
def dataset_files():
    files = sorted(p for p in DATA.rglob("*") if p.is_file() and not p.name.startswith("."))
    return files


def tree_sha(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(str(p.relative_to(ROOT)).encode() + b"\0" + sha256_file(p).encode() + b"\n")
    return h.hexdigest()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def dumps(obj):
    return json.dumps(obj, indent=1, sort_keys=True, allow_nan=False) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", type=Path, default=ANNOT / "label_sheet.csv")
    ap.add_argument("--provisional", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--repo", action="append", help="--provisional only: restrict the preview to these repositories")
    args = ap.parse_args()
    if args.provisional:
        out = (args.out or Path(tempfile.gettempdir()) / "ssmq_calibration_provisional").resolve()
        if (ROOT / "runs").resolve() in [out, *out.parents]:
            raise SystemExit("--provisional output must lie outside runs/")
        rows = provisional_rows(read_sheet(args.labels))
        summary = compute([r for r in rows if not args.repo or r["repo"] in args.repo], True, args.repo)
        out.mkdir(parents=True, exist_ok=True)
        (out / "summary_PROVISIONAL.json").write_text(dumps(summary))
        print(f"PROVISIONAL preview written to {out / 'summary_PROVISIONAL.json'} (pre-labels, not a sealed run)")
        return
    if args.repo:
        raise SystemExit("--repo is only allowed with --provisional; a sealed run covers every registered repository")
    rows = read_sheet(args.labels)
    check_human(rows)
    if RUN_DIR.exists():
        raise SystemExit(f"{RUN_DIR} already exists; sealed runs are never overwritten")
    if git("status", "--porcelain", "--", "eval/calibration", "docs/preregistration", "data/calibration"):
        raise SystemExit("harness, protocol or data has uncommitted changes; commit them before sealing")
    summary = compute(rows, False)
    stage = Path(tempfile.mkdtemp(prefix="calibration_v1_", dir=ROOT / "runs"))
    try:
        shutil.copyfile(args.labels, stage / "label_sheet.csv")
        (stage / "summary.json").write_text(dumps(summary))
        data = dataset_files()
        inputs = {str(p.relative_to(ROOT)): sha256_file(p) for p in data + [args.labels.resolve()]}
        inputs.update({h: sha256_file(ROOT / h) for h in HARNESS})
        manifest = {
            "run_id": RUN_ID, "experiment": "conflict_calibration",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": git("rev-parse", "HEAD"),
            "preregistration_commit": PROTOCOL.get("registration_commit") or git(
                "log", "--diff-filter=A", "--format=%H", "--", "docs/preregistration/conflict_calibration.md").splitlines()[-1],
            "protocol_sha256": sha256_file(PROTOCOL_PATH),
            "harness_sha256": tree_sha([ROOT / h for h in HARNESS]),
            "dataset_sha256": tree_sha(data + [args.labels.resolve()]),
            "command": "python3 eval/calibration/estimate.py" + (f" --labels {args.labels}" if args.labels !=
                                                                 ANNOT / "label_sheet.csv" else ""),
            "seeds": [SEED],
            "artifact_sha256": {n: sha256_file(stage / n) for n in ("summary.json", "label_sheet.csv")},
            "inputs": dict(sorted(inputs.items())),
            "python_version": platform.python_version(), "platform": platform.platform(),
            "schema_version": "11.0",
            "limitations": "Public API visibility and 90-day log retention; labels by two author-annotators after "
                           "the exploratory study; repository scope bounded by the pre-registered selection rule.",
        }
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        os.replace(stage, RUN_DIR)
    except BaseException:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    print(f"sealed {RUN_DIR}")


if __name__ == "__main__":
    main()
