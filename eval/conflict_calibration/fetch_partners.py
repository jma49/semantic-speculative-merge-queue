"""EXPLORATORY: for hand-labelled stale-base interaction candidates, list the main-branch commits that the PR's
head had never been tested with (compare <pr head>...<queue parent>), to identify the partner PR.
Cost: 1 REST compare call per case. Output: data/conflict_calibration_explore/compare_<pr>.json"""
import gzip, json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
BR = re.compile(r".*/pr-(\d+)-([0-9a-f]{40})")
CASES = {"TypeScript": [64410, 64922, 65562, 64910], "cargo": [17518, 17714, 17806]}
for stem, prs in CASES.items():
    d = json.loads(gzip.decompress((OUT / f"failures_{stem}.json.gz").read_bytes()))
    cases = json.loads((OUT / f"cases_{stem}.json").read_text())
    runs = {r["head_sha"]: r for r in d["runs"]}
    for pr in prs:
        c = next(c for c in cases if c["pr"] == pr)
        parent = BR.match(runs[c["group_head"]]["head_branch"]).group(2)
        body = json.loads(subprocess.check_output(["gh", "api", f"repos/{d['repo']}/compare/{c['pr_head_at_attempt']}...{parent}"]))
        slim = {"pr": pr, "pr_head": c["pr_head_at_attempt"], "queue_parent": parent,
                "merge_base": body["merge_base_commit"]["sha"], "merge_base_date": body["merge_base_commit"]["commit"]["committer"]["date"],
                "ahead_by": body["ahead_by"], "files": [f["filename"] for f in body["files"]],
                "commits": [{"sha": x["sha"], "date": x["commit"]["committer"]["date"], "msg": x["commit"]["message"].splitlines()[0]} for x in body["commits"]]}
        (OUT / f"compare_{pr}.json").write_text(json.dumps(slim, indent=1))
        print(f"=== {pr} merge_base {slim['merge_base'][:10]} {slim['merge_base_date']} ahead_by {slim['ahead_by']}")
        for x in slim["commits"]:
            print("  ", x["date"], x["sha"][:10], x["msg"][:100])
