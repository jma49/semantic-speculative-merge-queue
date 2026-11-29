"""Seal the preregistered 30-day native merge-queue audit (protocol.json) offline."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import platform
import re
from math import fsum, sqrt
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "protocol.json").read_text())
DATA = ROOT / "data/queue30"
RUN = ROOT / "runs/queue30"
START, END = SPEC["start_inclusive"], SPEC["end_exclusive"]
BRANCH = re.compile(r"^gh-readonly-queue/[^/]+(?:/[^/]+)*/pr-(\d+)-[0-9a-f]{40}$")


def ts(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def quantile(xs, q):
    xs = sorted(xs)
    pos = (len(xs) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def describe(xs):
    if not xs:
        return {"n": 0}
    # fsum is correctly rounded on every Python version; statistics.pstdev
    # changed its rounding between 3.9 and 3.11 and broke byte-identical checks.
    mu = fsum(xs) / len(xs)
    sd = sqrt(fsum((x - mu) ** 2 for x in xs) / len(xs))
    return {"n": len(xs), "mean": mu, "std": sd,
            **{f"p{int(q * 100)}": quantile(xs, q) for q in (.5, .9, .95, .99)}, "max": max(xs),
            **{f"share_above_{t}": sum(x > t for x in xs) / len(xs) for t in (12, 16, 20)},
            "share_outside_frozen_12pm4": sum(not 8 <= x <= 16 for x in xs) / len(xs)}


def analyze(raw):
    in_window = lambda e: START <= e["createdAt"] < END
    adds, removes, reasons = Counter(), Counter(), Counter()
    per_pr = defaultdict(int)
    older_admission = set()
    for pr in raw["prs"]:
        for e in pr["events"]:
            if e["__typename"] == "AddedToMergeQueueEvent":
                if in_window(e):
                    adds["events"] += 1
                    per_pr[pr["number"]] += 1
                elif e["createdAt"] < START:
                    older_admission.add(pr["number"])
            elif e["__typename"] == "RemovedFromMergeQueueEvent" and in_window(e):
                removes["events"] += 1
                reasons[e.get("reason") or "unreported"] += 1
    admitted = set(per_pr)
    runs = [w for w in raw["workflows"] if START <= w["created_at"] < END]
    if len(runs) != len(raw["workflows"]):
        raise ValueError("Workflow outside window")
    if len({w["id"] for w in runs}) != len(runs):
        raise ValueError("Duplicate workflow run")
    branch_prs, unparsed = set(), 0
    for w in runs:
        m = BRANCH.match(w["head_branch"] or "")
        if m:
            branch_prs.add(int(m.group(1)))
        else:
            unparsed += 1
    by_workflow = {}
    for name in sorted({w["name"] for w in runs}):
        group = [w for w in runs if w["name"] == name]
        done = [w for w in group if w["status"] == "completed" and w["run_started_at"] and w["updated_at"]]
        elapsed = [(ts(w["updated_at"]) - ts(w["run_started_at"])).total_seconds() / 60 for w in done]
        ok = [(ts(w["updated_at"]) - ts(w["run_started_at"])).total_seconds() / 60
              for w in done if w["conclusion"] == "success"]
        by_workflow[name] = {
            "runs": len(group), "conclusions": dict(Counter(str(w["conclusion"]) for w in group)),
            "missing_duration": len(group) - len(done),
            "retried_attempts": sum((w["run_attempt"] or 1) > 1 for w in group),
            "elapsed_min_all_completed": describe(elapsed), "elapsed_min_success": describe(ok)}
    return {
        "repo": raw["repo"], "eligible_prs": len(raw["prs"]),
        "max_timeline_pages": max(p["timeline_pages"] for p in raw["prs"]),
        "admissions": adds["events"], "removals": removes["events"],
        "removal_reasons": dict(sorted(reasons.items())),
        "distinct_admitted_prs": len(admitted),
        "readmitted_prs": sum(c > 1 for c in per_pr.values()),
        "readmission_events": sum(c - 1 for c in per_pr.values()),
        "admitted_with_older_admission": len(admitted & older_admission),
        "workflow_runs": len(runs), "unparsed_branches": unparsed,
        "branch_prs": len(branch_prs),
        "branch_prs_missing_admission": sorted(branch_prs - admitted),
        "admitted_without_workflow_branch": len(admitted - branch_prs),
        "workflow_day_ledger_days": len(raw["workflow_days"]),
        "workflow_day_total_matches": sum(d["total_count"] for d in raw["workflow_days"]) == len(runs),
        "by_workflow": by_workflow,
    }


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def inputs():
    return [*sorted(DATA.glob("*.json.gz")), HERE / "protocol.json", HERE / "fetch.py", Path(__file__).resolve()]


def summarize():
    out = {}
    for path in sorted(DATA.glob("*.json.gz")):
        raw = json.loads(gzip.decompress(path.read_bytes()))
        if (raw["start"], raw["end"]) != (START, END):
            raise ValueError(path)
        out[raw["repo"]] = analyze(raw)
    if sorted(out) != sorted(SPEC["repositories"]):
        raise ValueError("Repository set mismatch")
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    summary = encoded(summarize())
    if args.verify_only:
        manifest = json.loads((RUN / "manifest.json").read_text())
        for name, hashed in manifest["inputs"].items():
            if digest(ROOT / name) != hashed:
                raise ValueError(name)
        if (RUN / "summary.json").read_bytes() != summary or manifest["artifact_sha256"] != digest(RUN / "summary.json"):
            raise ValueError("queue30 summary mismatch")
        print("Verified queue30 audit inputs and regenerated summary.")
        return
    if (RUN / "manifest.json").exists():
        raise FileExistsError(RUN)
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "summary.json").write_bytes(summary)
    hashes = {str(p.relative_to(ROOT)): digest(p) for p in inputs()}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    data_files = [k for k in hashes if k.startswith("data/")]
    manifest = {
        "schema_version": "10.0", "run_id": "queue30", "experiment": "queue30",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(), "git_commit": commit or "anonymous-reproduction",
        "python_version": platform.python_version(), "platform": platform.platform(),
        "command": "python3 eval/queue30/fetch.py && python3 eval/queue30/analyze.py",
        "harness_sha256": sha256("".join(k + hashes[k] for k in sorted(hashes) if k not in data_files).encode()).hexdigest(),
        "dataset_sha256": sha256("".join(k + hashes[k] for k in sorted(data_files)).encode()).hexdigest(),
        "seeds": [], "artifact_sha256": digest(RUN / "summary.json"), "inputs": hashes,
        "limitations": SPEC["gaps"]}
    (RUN / "manifest.json").write_bytes(encoded(manifest))


if __name__ == "__main__":
    main()
