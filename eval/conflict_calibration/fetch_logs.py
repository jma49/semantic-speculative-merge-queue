"""EXPLORATORY: download logs of failed merge_group jobs listed in failures_<repo>.json.gz and add error excerpts.

Logs are untrusted text: stored gzipped under data/conflict_calibration_explore/logs/, only grepped.
Cost: 1 REST call per failed job (TypeScript + Cargo < 120 calls).
"""
from __future__ import annotations

import gzip
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
ERR = re.compile(r"##\[error\]|^error(\[E\d+\])?:|\bFAILED\b|panicked at|^failures:|Error: |AssertionError|"
                 r"test result: FAILED|failing\b|\d+ failing|Process completed with exit code|timed out|"
                 r"ETIMEDOUT|ECONNRESET|rate limit|No space left|The runner has received a shutdown|"
                 r"--- FAIL|^---- |\bfailed\b", re.I)
SKIP = re.compile(r"ubuntu-latest label will migrate", re.I)


def fetch(repo, job_id):
    out = subprocess.run(["gh", "api", "--allow-escape-sequences", f"repos/{repo}/actions/jobs/{job_id}/logs"],
                         capture_output=True)
    if out.returncode:
        return None, [f"<log unavailable: {out.stderr.decode(errors='replace')[:200]}>"]
    path = OUT / "logs" / f"{repo.replace('/', '_')}_{job_id}.log.gz"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(out.stdout, mtime=0))
    hits = []
    for line in out.stdout.decode(errors="replace").splitlines():
        line = re.sub(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ", "", line)
        line = re.sub(r"\x1b\[[0-9;]*m", "", line)
        if ERR.search(line) and not SKIP.search(line):
            hits.append(line[:300])
    return str(path.relative_to(ROOT)), hits[:150]


def main():
    for stem, repo in (("TypeScript", "microsoft/TypeScript"), ("cargo", "rust-lang/cargo")):
        p = OUT / f"failures_{stem}.json.gz"
        d = json.loads(gzip.decompress(p.read_bytes()))
        n = 0
        for run in d["failed_runs"]:
            for job in run["jobs"]:
                if job["conclusion"] == "failure" and not job.get("log_path"):
                    job["log_path"], job["log_hits"] = fetch(repo, job["id"])
                    n += 1
        p.write_bytes(gzip.compress(json.dumps(d, sort_keys=True).encode(), mtime=0))
        print(stem, "logs fetched", n)


if __name__ == "__main__":
    main()
