"""Fetch the BugsJS express faults at pinned commits and freeze what the experiment needs.

BugsJS (Gyimesi et al., ICST 2019) mirrors each subject project with four tags
per bug: Bug-N-original (buggy code), Bug-N-test (buggy code plus the tests
added by the fix), Bug-N-fix and Bug-N-full (fixed code plus those tests).
For each express bug we store:
  - the commit SHAs of Bug-N-full (experiment base) and Bug-N-test;
  - the fault patch git diff Bug-N-full..Bug-N-test restricted to lib/
    (reverting the developer's fix re-introduces the real fault);
  - an npm lockfile resolved for the base's package.json, so the same
    dependency versions are installed with `npm ci` at run and verify time.
Source trees and node_modules are not redistributed; they are fetched at run
time from the pinned SHAs. Express and the BugsJS mirror are MIT-licensed
(LICENSE copied from the mirror).

    python3 eval/bugsjs_v11/fetch.py [--workdir DIR]
"""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.bugsjs_v11 import workspace  # noqa: E402

DATA = ROOT / "data/bugsjs_express"


def git(repo, *args, text=True):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=text, check=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--workdir", type=Path, default=workspace.default_workdir())
    args = parser.parse_args()
    mirror = workspace.mirror(args.workdir)
    names = git(mirror, "tag", "--list", "Bug-*").split()
    tags = {t: git(mirror, "rev-parse", t + "^{commit}").strip() for t in names}
    numbers = sorted(int(t.split("-")[1]) for t in tags if t.count("-") == 2 and t.endswith("-full"))
    bugs = []
    (DATA / "locks").mkdir(parents=True, exist_ok=True)
    for n in numbers:
        base, buggy = tags[f"Bug-{n}-full"], tags[f"Bug-{n}-test"]
        patch = git(mirror, "diff", "--no-color", "--no-ext-diff", base, buggy, "--", "lib")
        files = sorted(git(mirror, "diff", "--name-only", base, buggy, "--", "lib").split())
        other = sorted(set(git(mirror, "diff", "--name-only", base, buggy).split()) - set(files))
        tree = workspace.checkout(args.workdir, f"Bug-{n}", base)
        lock = workspace.resolve_lock(tree)
        (DATA / "locks" / f"Bug-{n}.package-lock.json").write_bytes(lock)
        bugs.append({"bug": f"Bug-{n}", "base_tag": f"Bug-{n}-full", "base_sha": base,
                     "buggy_tag": f"Bug-{n}-test", "buggy_sha": buggy, "fault_files": files,
                     "other_changed_files": other, "fault_patch": patch,
                     "base_commit_date": git(mirror, "log", "-1", "--format=%cI", tags[f"Bug-{n}-original"]).strip(),
                     "lockfile_sha256": sha256(lock).hexdigest()})
        print(f"Bug-{n}: {files} lock {len(lock)} bytes")
    head = git(mirror, "rev-parse", "HEAD").strip()
    (DATA / "LICENSE").write_text(git(mirror, "show", f"{head}:LICENSE"))
    (DATA / "bugs.json").write_text(json.dumps(bugs, indent=2, sort_keys=True) + "\n")
    (DATA / "provenance.json").write_text(json.dumps({
        "source": workspace.MIRROR_URL, "mirror_head_sha": head,
        "benchmark": "BugsJS: a benchmark of JavaScript bugs (Gyimesi et al., ICST 2019, doi:10.1109/ICST.2019.00019)",
        "license": "MIT (express and the BugsJS mirror); patches derived from MIT-licensed code, LICENSE included",
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(), "node_version": workspace.node_version(),
        "npm_version": workspace.npm_version(), "platform": platform.platform(),
        "lockfiles": "npm install --package-lock-only --ignore-scripts at each Bug-N-full package.json, "
                     "resolved against the public npm registry on the fetch date"}, indent=2) + "\n")


if __name__ == "__main__":
    main()
