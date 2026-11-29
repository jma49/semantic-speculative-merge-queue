"""EXPLORATORY: per-PR head-update timelines for every PR admitted to the native queue in data/queue30, plus PR file
lists, so that the exposure denominator (pairs of PRs never co-tested before the queue) can be computed.
Cost: ceil(N/30) GraphQL calls for timelines + 1 REST call per PR without a cached file list
(TypeScript: files from data/traces + data/warmup_expansion where available). Output: exposure_<repo>.json.gz
"""
from __future__ import annotations

import ast
import gzip
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
Q = """query($ids:[ID!]!){nodes(ids:$ids){... on PullRequest{number headRefOid mergedAt
 timelineItems(first:100,itemTypes:[PULL_REQUEST_COMMIT,HEAD_REF_FORCE_PUSHED_EVENT]){pageInfo{hasNextPage}
 nodes{__typename ... on PullRequestCommit{commit{oid committedDate}} ... on HeadRefForcePushedEvent{createdAt afterCommit{oid}}}}}}}"""


def gh(*args):
    return json.loads(subprocess.check_output(["gh", "api", *args]))


def cached_files(stem):
    files = {}
    for path in [ROOT / "data/traces/microsoft_TypeScript.json", ROOT / "data/warmup_expansion/microsoft_TypeScript.json"] \
            if stem == "TypeScript" else []:
        for rec in json.loads(path.read_text()):
            f = rec["files"]
            files[int(rec["number"])] = ast.literal_eval(f) if isinstance(f, str) else f  # stored as python-list repr
    return files


def main():
    for stem, repo in (("TypeScript", "microsoft/TypeScript"), ("cargo", "rust-lang/cargo")):
        q = json.loads(gzip.decompress((ROOT / f"data/queue30/{stem}.json.gz").read_bytes()))
        admitted = [pr for pr in q["prs"] if any(e["__typename"] == "AddedToMergeQueueEvent" for e in pr["events"])]
        heads = {}
        for i in range(0, len(admitted), 30):
            for node in gh("graphql", "-f", f"query={Q}", *sum((["-f", f"ids[]={p['id']}"] for p in admitted[i:i + 30]), []))["data"]["nodes"]:
                heads[node["number"]] = node
        files = cached_files(stem)
        fetched = 0
        for pr in admitted:
            if pr["number"] not in files:
                pages = gh("--paginate", "--slurp", f"repos/{repo}/pulls/{pr['number']}/files?per_page=100")
                files[pr["number"]] = [f["filename"] for page in pages for f in page]
                fetched += 1
        out = {"repo": repo, "exploratory": True, "heads": heads,
               "files": {n: files[n] for n in (p["number"] for p in admitted)}}
        (OUT / f"exposure_{stem}.json.gz").write_bytes(gzip.compress(json.dumps(out, sort_keys=True).encode(), mtime=0))
        print(stem, "admitted", len(admitted), "timelines", len(heads), "file lists fetched", fetched,
              "truncated timelines", sum(h["timelineItems"]["pageInfo"]["hasNextPage"] for h in heads.values()))


if __name__ == "__main__":
    main()
