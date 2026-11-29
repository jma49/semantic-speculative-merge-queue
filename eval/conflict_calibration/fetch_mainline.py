"""EXPLORATORY: first-line messages and committer dates of main-branch commits since 2026-08-01 (TypeScript main,
Cargo master) to time every PR landing, including landings before the 30-day queue window.
Cost: 1 REST call per 100 commits (measured below). Output: mainline_<repo>.json.gz"""
import gzip, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/conflict_calibration_explore"
for stem, repo, branch in (("TypeScript", "microsoft/TypeScript", "main"), ("cargo", "rust-lang/cargo", "master")):
    pages = json.loads(subprocess.check_output(["gh", "api", "--paginate", "--slurp",
        f"repos/{repo}/commits?sha={branch}&since=2026-08-01T00:00:00Z&until=2026-11-27T00:00:00Z&per_page=100"]))
    rows = [{"sha": c["sha"], "date": c["commit"]["committer"]["date"], "parents": len(c["parents"]),
             "msg": c["commit"]["message"].splitlines()[0]} for p in pages for c in p]
    (OUT / f"mainline_{stem}.json.gz").write_bytes(gzip.compress(json.dumps(rows).encode(), mtime=0))
    print(stem, len(rows), "commits,", len(pages), "pages")
