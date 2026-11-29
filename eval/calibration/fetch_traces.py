"""1000-merged-PR traces with complete file paths for every pre-registered calibration repository.

Reuses eval/warmup_expansion/fetch.py unchanged (search-cohort enumeration with interval splitting, GraphQL file
pagination, merge-commit path recovery above the 3000-file API cap, path count == changedFiles or fail closed);
only the repository list, the cutoff and the output directory come from the calibration protocol.
Output: data/calibration/traces/<owner>_<name>.json and .selection.json (same format as data/warmup_expansion).

Usage: python3 eval/calibration/fetch_traces.py --cache <dir outside the repository> [repo ...]
"""
from __future__ import annotations

import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import eval.warmup_expansion.fetch as wf  # noqa: E402
from eval.calibration.common import DATA, PROTOCOL, PROTOCOL_PATH, repos  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("repo", nargs="*")
    args = ap.parse_args()
    targets = args.repo or repos()
    if set(targets) - set(repos()):
        raise SystemExit("only pre-registered repositories may be fetched")
    wf.SPEC = {"cutoff_utc_inclusive": PROTOCOL["trace"]["cutoff_utc_inclusive"], "repositories": targets}
    wf.OUT = DATA / "traces"
    wf.OUT.mkdir(parents=True, exist_ok=True)
    fingerprint = sha256(PROTOCOL_PATH.read_bytes()).hexdigest()[:16]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda r: wf.fetch_repo(r, args.cache / fingerprint), targets))


if __name__ == "__main__":
    main()
