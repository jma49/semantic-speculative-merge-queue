"""1000-merged-PR traces with complete file paths for every pre-registered calibration repository.

Reuses eval/warmup_expansion/fetch.py unchanged (search-cohort enumeration with interval splitting, GraphQL file
pagination, merge-commit path recovery above the 3000-file API cap, path count == changedFiles or fail closed);
only the repository list, the cutoff and the output directory come from the calibration protocol. When GitHub's
path list disagrees with changedFiles for a PR below the 3000-path cap, that PR's paths are recovered from its merge
commit as well (logged in data/calibration/traces/path_recoveries.json); a path listed twice (type change) is
deduplicated when the unique count equals changedFiles (logged). If the recovered paths equal the API list
exactly, the PR is kept with changed_files_count_stale=true (a logged deviation: GitHub's counter is stale);
otherwise the fetch still fails closed.
Output: data/calibration/traces/<owner>_<name>.json and .selection.json (same format as data/warmup_expansion).

Usage: python3 eval/calibration/fetch_traces.py --cache <dir outside the repository> [repo ...]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import eval.warmup_expansion.fetch as wf  # noqa: E402
from eval.calibration.common import DATA, PROTOCOL, PROTOCOL_PATH, repos  # noqa: E402


MISMATCH = re.compile(r"#(\d+): (\d+) of (\d+) paths")


def repair_batch(repo, cache, number, ledger):
    """The warm-up fetcher fails closed when GitHub's path list disagrees with changedFiles (seen: more listed paths
    than changedFiles). Rebuild that one 20-PR batch with the same queries; for the disagreeing PR use the merge-commit
    diff against its first parent (the warm-up fetcher's own recovery). The PR is kept only if the recovered count
    equals changedFiles; otherwise the fetch still fails closed. Each repair is logged in path_recoveries.json."""
    directory = cache / repo.replace("/", "_")
    cohort, _ = json.loads((directory / "cohort.json").read_text())
    idx = next(i for i, r in enumerate(cohort) if r["number"] == number)
    offset = idx - idx % 20
    batch = cohort[offset:offset + 20]
    nodes = wf.graphql(wf.DETAIL, ids=[r["id"] for r in batch])["nodes"]
    group = []
    for ref, node in zip(batch, nodes):
        if (ref["id"], ref["mergedAt"]) != (node["id"], node["mergedAt"]):
            raise ValueError("PR identity mismatch")
        page, files = node["files"], []
        while True:
            files.extend(f["path"] for f in page["nodes"])
            if not page["pageInfo"]["hasNextPage"]:
                break
            page = wf.graphql(wf.MORE, id=ref["id"], after=page["pageInfo"]["endCursor"])["node"]["files"]
        recovered, agree = None, False
        if len(files) != len(set(files)) and len(set(files)) == node["changedFiles"]:
            # the API lists a path twice when its type changes (e.g. symlink -> file: "removed" + "added")
            ledger.append({"repo": repo, "number": node["number"], "api_paths": len(files),
                           "unique_api_paths": len(set(files)), "changed_files": node["changedFiles"],
                           "deduplicated": True})
            files = sorted(set(files))
        if len(set(files)) != node["changedFiles"] or (len(files) == 3000 and node["changedFiles"] > 3000):
            api = sorted(set(files))
            files, recovered = wf.recover_paths(repo, ref["id"], cache)
            # Accept a stale changedFiles counter only when two independent sources (API path list below the cap
            # and the merge-commit diff) agree exactly; logged as a deviation from the count check.
            agree = len(api) < 3000 and sorted(set(files)) == api
            ledger.append({"repo": repo, "number": node["number"], "api_paths": len(api),
                           "changed_files": node["changedFiles"], "recovered_paths": len(files),
                           "merge_commit": recovered, "accepted_because_api_and_git_agree": agree})
        if not agree and (len(set(files)) != node["changedFiles"] or len(files) != node["changedFiles"]):
            raise ValueError(f'{repo} #{node["number"]}: {len(files)} of {node["changedFiles"]} paths after recovery')
        group.append(dict(repo=repo, number=node["number"], merged_at=node["mergedAt"], created_at=node["createdAt"],
                          base=node["baseRefName"], additions=node["additions"], deletions=node["deletions"],
                          changed_files_count=node["changedFiles"], files=sorted(files),
                          **({"paths_recovered_from_merge_commit": recovered} if recovered else {}),
                          **({"changed_files_count_stale": True} if agree else {})))
    wf.save(directory / f"batch-{offset}.json", group)


def fetch_with_repairs(repo, cache, ledger):
    for _ in range(50):
        try:
            return wf.fetch_repo(repo, cache)
        except ValueError as exc:
            m = MISMATCH.search(str(exc))
            if not m or "after recovery" in str(exc):
                raise
            repair_batch(repo, cache, int(m.group(1)), ledger)
    raise RuntimeError(f"{repo}: too many repairs")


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
    ledger = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda r: fetch_with_repairs(r, args.cache / fingerprint, ledger), targets))
    if ledger:
        path = wf.OUT / "path_recoveries.json"
        old = json.loads(path.read_text()) if path.exists() else []
        keep = {(x["repo"], x["number"]): x for x in old + ledger}
        path.write_text(json.dumps([keep[k] for k in sorted(keep)], indent=1) + "\n")


if __name__ == "__main__":
    main()
