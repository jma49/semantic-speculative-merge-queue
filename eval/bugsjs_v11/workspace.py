"""Fetch-at-run-time workspace for the BugsJS express experiment.

Downloaded code lives outside the tracked tree (default .cache/bugsjs, or
$SSMQ_BUGSJS_WORKDIR). Each bug gets its own checkout of a pinned commit and
an `npm ci --ignore-scripts` install from the frozen lockfile; install
scripts of downloaded packages are never run.
"""
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
MIRROR_URL = "https://github.com/BugsJS/express"
TOOLS = Path(__file__).resolve().parent / "tools"


def default_workdir():
    return Path(os.environ.get("SSMQ_BUGSJS_WORKDIR", ROOT / ".cache/bugsjs"))


def run(cmd, cwd=None, timeout=900):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True, timeout=timeout).stdout


def node_version():
    return run(["node", "--version"]).strip()


def npm_version():
    return run(["npm", "--version"]).strip()


def mirror(workdir):
    path = Path(workdir) / "express.git"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--quiet", "--bare", MIRROR_URL, str(path)])
    return path


def checkout(workdir, name, sha):
    """Clean working tree of commit `sha` at <workdir>/trees/<name> (recreated if it drifted)."""
    tree = Path(workdir) / "trees" / name
    repo = mirror(workdir)
    if tree.exists():
        head = run(["git", "-C", str(tree), "rev-parse", "HEAD"]).strip()
        dirty = run(["git", "-C", str(tree), "status", "--porcelain", "--untracked-files=no"]).strip()
        if head == sha and not dirty:
            return tree
        shutil.rmtree(tree)
        run(["git", "-C", str(repo), "worktree", "prune"])
    tree.parent.mkdir(parents=True, exist_ok=True)
    try:
        run(["git", "-C", str(repo), "cat-file", "-e", sha + "^{commit}"])
    except subprocess.CalledProcessError:
        run(["git", "-C", str(repo), "fetch", "--quiet", "--tags", MIRROR_URL])
    run(["git", "-C", str(repo), "worktree", "add", "--quiet", "--detach", str(tree), sha])
    return tree


def resolve_lock(tree):
    """Resolve a lockfile for the tree's package.json without installing anything."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(Path(tree) / "package.json", Path(tmp) / "package.json")
        run(["npm", "install", "--package-lock-only", "--ignore-scripts", "--no-audit", "--no-fund",
             "--loglevel=error"], cwd=tmp)
        return (Path(tmp) / "package-lock.json").read_bytes()


def install(tree, lock_bytes):
    """npm ci from the frozen lockfile (skipped when the same lockfile is already installed)."""
    tree = Path(tree)
    marker = tree / "node_modules" / ".ssmq-lock-sha256"
    digest = sha256(lock_bytes).hexdigest()
    if marker.exists() and marker.read_text() == digest:
        return
    (tree / "package-lock.json").write_bytes(lock_bytes)
    run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund", "--loglevel=error"], cwd=tree)
    marker.write_text(digest)


def ensure_tools():
    """Install the pinned parser (acorn) for tools/jsfacts.js from tools/package-lock.json."""
    if not (TOOLS / "node_modules/acorn/package.json").exists():
        run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund", "--loglevel=error"], cwd=TOOLS)
    return TOOLS
