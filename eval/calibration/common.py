"""Shared constants and helpers for the pre-registered interaction-rate calibration.

Everything protocol-defined (window, regexes, decision-tree order, estimator settings) is read from the frozen
protocol JSON, docs/preregistration/conflict_calibration_protocol.json, whose SHA-256 goes into every manifest.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_PATH = ROOT / "docs/preregistration/conflict_calibration_protocol.json"
PROTOCOL = json.loads(PROTOCOL_PATH.read_text())
START = PROTOCOL["window"]["start_inclusive"]
END = PROTOCOL["window"]["end_exclusive"]
DATA = ROOT / "data/calibration"
ANNOT = ROOT / "annotation/calibration"
RX = {k: re.compile(v, re.I | re.M) for k, v in PROTOCOL["regex"].items()}
QUEUE_BRANCH = re.compile(r"^gh-readonly-queue/(?P<base>.+)/pr-(?P<pr>\d+)-(?P<sha>[0-9a-f]{40})$")
CLASSES = tuple(PROTOCOL["decision_tree"]["classes"])


def repos():
    r = PROTOCOL["repositories"]
    if not isinstance(r, list):
        raise RuntimeError("protocol repositories not frozen")
    return [x["repo"] for x in r]


def stem(repo: str) -> str:
    return repo.replace("/", "_")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parse_branch(branch):
    m = QUEUE_BRANCH.match(branch or "")
    return (int(m.group("pr")), m.group("sha"), m.group("base")) if m else (None, None, None)


def parent_dirs(files):
    return {f.rpartition("/")[0] for f in files}
