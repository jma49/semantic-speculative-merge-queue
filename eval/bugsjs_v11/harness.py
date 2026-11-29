"""Executable suspect ranking on real, non-authored JavaScript faults (BugsJS express; review change 5).

Same regimes as the QuixBugs experiment (eval/quixbugs_v7.py), with real
faults instead of authored ones:

  base        Bug-N-full (developer fix plus the tests it added), pinned SHA
  fault PR    the fix reverted in lib/ (data/bugsjs_express/bugs.json)
  suite       mocha over test/*.js, run twice per tree; a tree fails iff some
              test that passed in both runs on the unmodified base fails in
              both runs on the tree (tests already failing on this Node
              version are excluded and counted; one-run timing flakes ignored)
  sibling       fault + neutral edit (`void 0;` as first statement) in the
                named function of the same file nearest to the faulty one
  same_function fault + neutral edit in the faulty function itself
  two_faults    fault + a second real express fault that applies cleanly to
                this base and fails the suite on its own + neutral edit in a
                third function of the first fault's file
Each case runs under both ID polarities (fault 'a', neutral 'z', and
reversed; the second fault is 'm'). Rankers: the JavaScript port of the
function-level ranker and of the matched file-level ranker
(eval/bugsjs_v11/ranker.py), with the failure report ('full') or without it
('absent'). For every ranking the batch without the top-ranked PR is executed
(complement_pass). Bugs whose fault does not fail the green suite on this
Node version, and regimes that cannot be built, are recorded with the reason.

    python3 eval/bugsjs_v11/fetch.py           # once: pinned SHAs, patches, lockfiles
    python3 eval/bugsjs_v11/harness.py         # execute and seal runs/v11_bugsjs_express
    python3 eval/bugsjs_v11/harness.py --verify-only [--reexecute]
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from difflib import SequenceMatcher
from hashlib import sha256
from itertools import combinations
import json
from math import comb
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from eval.bugsjs_v11 import ranker, workspace  # noqa: E402
from eval.v11 import common  # noqa: E402

DATA = ROOT / "data/bugsjs_express"
RUN = ROOT / "runs/v11_bugsjs_express"
HERE = Path(__file__).resolve().parent
REPORTER = HERE / "tools/json_reporter.js"
KINDS = ("sibling", "same_function", "two_faults")
NEUTRAL = "void 0;"


# ---------------------------------------------------------------- trees and execution
def source_files(tree):
    files = {}
    for path in sorted((tree / "lib").rglob("*.js")) + sorted((tree / "test").glob("*.js")):
        files[path.relative_to(tree).as_posix()] = path.read_text()
    return files


def apply_patch(base_files, patch):
    """Apply a git diff to copies of the base files (exact context, no fuzz); None if it does not apply."""
    with tempfile.TemporaryDirectory() as tmp:
        for rel, text in base_files.items():
            (Path(tmp) / rel).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / rel).write_text(text)
        (Path(tmp) / "fault.diff").write_text(patch)
        proc = subprocess.run(["git", "apply", "--whitespace=nowarn", "fault.diff"], cwd=tmp,
                              capture_output=True, text=True)
        if proc.returncode:
            return None
        touched = subprocess.run(["git", "apply", "--numstat", "fault.diff"], cwd=tmp, capture_output=True,
                                 text=True, check=True).stdout.split("\n")
        names = [line.split("\t")[2] for line in touched if line.strip()]
        return {rel: (Path(tmp) / rel).read_text() for rel in names}


def merge(base, texts):
    """Combine several edited versions of one file by merging their line edits against base.

    Raises ValueError when two edits replace overlapping base lines."""
    lines = base.splitlines(keepends=True)
    edits = []
    for order, text in enumerate(texts):
        new = text.splitlines(keepends=True)
        for op, i1, i2, j1, j2 in SequenceMatcher(None, lines, new, autojunk=False).get_opcodes():
            if op != "equal":
                edits.append((i1, i2, order, new[j1:j2]))
    edits.sort(key=lambda e: (e[0], e[1], e[2]))
    out, cursor = [], 0
    for i1, i2, _, replacement in edits:
        if i1 < cursor:
            raise ValueError("overlapping edits")
        out.extend(lines[cursor:i1])
        out.extend(replacement)
        cursor = max(cursor, i2)
    out.extend(lines[cursor:])
    return "".join(out)


def combine(base_files, prs):
    paths = sorted({p for _, files in prs for p in files})
    return {p: merge(base_files[p], [files[p] for _, files in prs if p in files]) for p in paths}


class Bench:
    """One bug's checked-out base tree, its green test set and memoized executions."""

    def __init__(self, bug, workdir):
        self.bug = bug
        self.tree = workspace.checkout(workdir, bug["bug"], bug["base_sha"])
        lock = (DATA / "locks" / f"{bug['bug']}.package-lock.json").read_bytes()
        if sha256(lock).hexdigest() != bug["lockfile_sha256"]:
            raise ValueError("lockfile hash")
        workspace.install(self.tree, lock)
        self.base = source_files(self.tree)
        self.cache = {}
        first, second = self.mocha({}), self.mocha({})
        passed = lambda report: {r["full_title"] for r in report if r["state"] == "passed"}
        self.all_tests = sorted({r["full_title"] for r in first + second if not r.get("hook")})
        self.green = passed(first) & passed(second)
        self.base_failing = len(self.all_tests) - len(self.green)

    def mocha(self, override):
        # mocha 1.x-6.x ship bin/_mocha; later versions (pulled in by "mocha": "*") ship bin/mocha.js
        mocha = next((self.tree / "node_modules/mocha/bin" / name for name in ("_mocha", "mocha.js", "mocha")
                      if (self.tree / "node_modules/mocha/bin" / name).exists()), None)
        if mocha is None:
            raise RuntimeError(f"{self.bug['bug']}: no mocha entry point installed")
        env_file = self.tree / "test/support/env.js"
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.json"
            try:
                for rel, text in override.items():
                    (self.tree / rel).write_text(text)
                cmd = ["node", str(mocha), "--reporter", str(REPORTER)]
                version = json.loads((self.tree / "node_modules/mocha/package.json").read_text())["version"]
                if int(version.split(".")[0]) >= 4:
                    cmd.append("--exit")          # mocha >= 4 no longer exits while handles stay open
                if env_file.exists():
                    cmd += ["--require", "test/support/env"]
                try:
                    proc = subprocess.run(cmd + ["test/"], cwd=self.tree, capture_output=True, text=True,
                                          stdin=subprocess.DEVNULL, timeout=180,
                                          env=dict(os.environ, SSMQ_REPORT=str(report), NODE_ENV="test",
                                                   NO_DEPRECATION="express"))
                    tail = proc.stdout[-2000:] + "\n" + proc.stderr[-2000:]
                except subprocess.TimeoutExpired:
                    tail = "timed out after 180 s"   # a report written at 'end' is still complete
            finally:
                for rel in override:
                    (self.tree / rel).write_text(self.base[rel])
            if not report.exists():
                raise RuntimeError(f"{self.bug['bug']}: mocha wrote no report: {tail}")
            return json.loads(report.read_text())

    def execute(self, prs, fresh=False):
        """(passes, failures) for base + PRs; failures are green tests that failed or did not run.

        fresh=True runs the tree again even if it was executed before (stability check)."""
        override = combine(self.base, prs)
        key = tuple(sorted((p, sha256(t.encode()).hexdigest()) for p, t in override.items()))
        if fresh or key not in self.cache:
            # Two runs per tree; a green test counts as failing only if it fails (or does not run)
            # in both, which suppresses the occasional timing flake of 2014-2017 tests on modern Node.
            runs = [self.mocha(override), self.mocha(override)]
            passed = [{r["full_title"] for r in report if r["state"] == "passed"} for report in runs]
            stacks = {r["full_title"]: r.get("stack", "") for r in runs[0] if r["state"] == "failed"}
            failures = [{"full_title": t, "stack": stacks.get(t, "")} for t in sorted(self.green)
                        if t not in passed[0] and t not in passed[1]]
            self.cache[key] = (not failures, failures, override)
        return self.cache[key]


# ---------------------------------------------------------------- case construction
def named_functions(file_facts):
    counts = {}
    for f in file_facts["functions"]:
        counts[f["name"]] = counts.get(f["name"], 0) + 1
    return [f for f in file_facts["functions"]
            if f["name"] != ranker.ANON and counts[f["name"]] == 1 and f["body_open"] is not None]


def neutral_edit(text, fn, at_end=False):
    """Insert a behaviour-preserving statement as the first (or, at_end, the last) statement of fn's body.

    The last-statement form is used only when the first-statement edit would
    overlap the fault's own edit lines; it is placed before the closing brace, so
    it never runs after a return and never changes behaviour."""
    if at_end:
        at = fn["body_close"]
        return text[:at] + "  " + NEUTRAL + "\n" + text[at:]
    at = fn["body_open"] + 1
    return text[:at] + "\n  " + NEUTRAL + text[at:]


def fault_function(base_facts, fault_files):
    """Innermost uniquely named function changed by the fault (first faulty file with one)."""
    for rel, text in sorted(fault_files.items()):
        new = ranker.facts({rel: text})[rel]
        names = ranker.changed_symbols(base_facts[rel], new) - {ranker.ANON, "<syntax>"}
        cands = [f for f in named_functions(base_facts[rel]) if f["name"] in names]
        if cands:
            return rel, min(cands, key=lambda f: (f["end_line"] - f["start_line"], f["start_line"]))
    return None, None


def disjoint(a, b):
    return a["end_line"] < b["start_line"] or b["end_line"] < a["start_line"]


def nearest(functions, anchor, exclude=()):
    pool = [f for f in functions if f["name"] != anchor["name"] and disjoint(f, anchor)
            and f["name"] not in exclude]
    return min(pool, key=lambda f: (abs(f["start_line"] - anchor["start_line"]), f["start_line"]), default=None)


def run_bug(args):
    bug, others, workdir = args
    try:
        bench = Bench(bug, workdir)
    except (RuntimeError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as err:
        return {"bug": bug["bug"], "base_sha": bug["base_sha"], "cases": [], "skipped": {},
                "status": "test environment unavailable on this Node version: " + str(err).splitlines()[0]}
    base_facts = ranker.facts(bench.base)
    out = {"bug": bug["bug"], "base_sha": bug["base_sha"], "tests_total": len(bench.all_tests),
           "tests_green": len(bench.green), "tests_failing_on_base": bench.base_failing, "cases": [],
           "skipped": {}}
    fault = apply_patch(bench.base, bug["fault_patch"])
    if not fault:
        out["status"] = "fault patch does not apply"
        return out
    passes, failures, _ = bench.execute([("fault", fault)])
    again = bench.execute([("fault", fault)], fresh=True)
    out["fault_failing_green_tests"] = len(failures)
    if passes:
        out["status"] = "fault not exposed by the green suite on this Node version"
        return out
    if [f["full_title"] for f in again[1]] != [f["full_title"] for f in failures]:
        out["status"] = "fault exposure unstable across two runs"
        return out
    rel, fn = fault_function(base_facts, fault)
    if fn is None:
        out["status"] = "fault changes no uniquely named function"
        return out
    out.update(status="exposed", fault_file=rel, fault_function=fn["name"])
    functions = named_functions(base_facts[rel])
    second = None
    for other in others:
        cand = apply_patch(bench.base, other["fault_patch"])
        if not cand:
            continue
        orel, ofn = fault_function(base_facts, cand)
        if ofn is None or (orel == rel and not disjoint(ofn, fn)) or (orel == rel and ofn["name"] == fn["name"]):
            continue
        try:
            ok, fails, _ = bench.execute([("second", cand)])
            combine(bench.base, [("fault", fault), ("second", cand)])
        except ValueError:
            continue
        if not ok:
            second = (other["bug"], orel, ofn, cand)
            break
    for kind in KINDS:
        if kind == "sibling":
            target = nearest(functions, fn)
        elif kind == "same_function":
            target = fn
        else:
            if second is None:
                out["skipped"][kind] = "no second express fault applies to and fails on this base"
                continue
            exclude = {second[2]["name"]} if second[1] == rel else set()
            target = nearest(functions, fn, exclude)
        if target is None:
            out["skipped"][kind] = "no suitable function for the neutral edit"
            continue
        neutral, placement = None, None
        for at_end in (False, True):
            candidate = {rel: neutral_edit(bench.base[rel], target, at_end)}
            try:
                combine(bench.base, [("f", fault), *([("m", second[3])] if kind == "two_faults" else []),
                                     ("n", candidate)])
            except ValueError:
                continue
            neutral, placement = candidate, ("body_end" if at_end else "body_start")
            break
        if neutral is None:
            out["skipped"][kind] = "neutral edit overlaps the fault edit at both body ends"
            continue
        pair = []          # both ID polarities, or neither
        for reverse in (False, True):
            ids = ("z", "a") if reverse else ("a", "z")
            prs = [(ids[0], fault)]
            if kind == "two_faults":
                prs.append(("m", second[3]))
            prs.append((ids[1], neutral))
            try:
                passes, failures, executed = bench.execute(prs)
            except ValueError:
                out["skipped"][kind] = "neutral edit overlaps the fault edit"
                break
            if passes:
                out["skipped"][kind] = "batch with the fault passes (fault masked in this combination)"
                break
            if bench.execute([(ids[1], neutral)])[0] is not True:
                out["skipped"][kind] = "neutral edit alone fails the green suite"
                break
            pr_facts = {pid: ranker.facts(files) for pid, files in prs}
            executed_facts = ranker.facts({**bench.base, **executed})
            outcomes = {}
            for signal, report in (("full", failures), ("absent", [])):
                context = ranker.Context(base_facts, executed_facts, report)
                for name, use_fn in (("ast", True), ("file", False)):
                    score = ranker.scores(prs, base_facts, pr_facts, context, use_fn)
                    order = ranker.rank(score)
                    remaining = [p for p in prs if p[0] != order[0]]
                    outcomes[f"{signal}_{name}"] = {
                        "ranking": order, "scores": [round(score[p], 6) for p in order],
                        "top_tied": score[order[0]] == score[order[1]],
                        "top1_fault": order[0] != ids[1],
                        "complement_pass": bench.execute(remaining)[0]}
            pair.append({
                "kind": kind, "reverse_ids": reverse, "fault_ids": [p[0] for p in prs[:-1]],
                "neutral_id": ids[1], "neutral_function": target["name"], "neutral_placement": placement,
                "second_fault": None if kind != "two_faults" else {"bug": second[0], "file": second[1],
                                                                    "function": second[2]["name"]},
                "failing_green_tests": len(failures), "outcomes": outcomes})
        if kind not in out["skipped"]:
            out["cases"].extend(pair)
    out["distinct_executed_trees"] = len(bench.cache)
    return out


def evaluate(workdir, jobs):
    workspace.ensure_tools()
    bugs = json.loads((DATA / "bugs.json").read_text())
    bugs.sort(key=lambda b: int(b["bug"].split("-")[1]))
    tasks = []
    for i, bug in enumerate(bugs):
        others = bugs[i + 1:] + bugs[:i]
        tasks.append((bug, others, workdir))
    with ProcessPoolExecutor(jobs) as pool:
        results = list(pool.map(run_bug, tasks))
    return {"node_version": workspace.node_version(), "bugs": results}


# ---------------------------------------------------------------- summary
def sign_p(wins, losses):
    n = wins + losses
    if not n:
        return 1.0
    tail = min(wins, losses)
    return min(1.0, 2 * sum(comb(n, i) for i in range(tail + 1)) / 2 ** n)


def summarize(payload):
    bugs = payload["bugs"]
    out = {"node_version": payload["node_version"], "bugs_total": len(bugs),
           "status_counts": {}, "regimes": {}}
    for b in bugs:
        out["status_counts"][b["status"]] = out["status_counts"].get(b["status"], 0) + 1
    exposed = [b for b in bugs if b["status"] == "exposed"]
    out["bugs_exposed"] = [b["bug"] for b in exposed]
    for kind in KINDS:
        cases = [(b["bug"], c) for b in exposed for c in b["cases"] if c["kind"] == kind]
        block = {"cases": len(cases), "bugs": len({bug for bug, _ in cases}),
                 "skipped_bugs": {b["bug"]: b["skipped"][kind] for b in exposed if kind in b["skipped"]}}
        for signal in ("full", "absent"):
            for name in ("ast", "file"):
                k = f"{signal}_{name}"
                block[k] = {"top1_fault": sum(c["outcomes"][k]["top1_fault"] for _, c in cases),
                            "complement_pass": sum(c["outcomes"][k]["complement_pass"] for _, c in cases),
                            "top_tied": sum(c["outcomes"][k]["top_tied"] for _, c in cases),
                            "top1_fault_when_tied": sum(c["outcomes"][k]["top1_fault"] and c["outcomes"][k]["top_tied"]
                                                        for _, c in cases)}
            # paired AST vs file over identical cases (discordant pairs, exact sign test)
            wins = sum(c["outcomes"][f"{signal}_ast"]["top1_fault"] and not c["outcomes"][f"{signal}_file"]["top1_fault"]
                       for _, c in cases)
            losses = sum(c["outcomes"][f"{signal}_file"]["top1_fault"] and not c["outcomes"][f"{signal}_ast"]["top1_fault"]
                         for _, c in cases)
            block[f"{signal}_ast_vs_file"] = {"ast_only": wins, "file_only": losses, "sign_test_p": sign_p(wins, losses)}
            # both polarities correct = robust to the ID tie-break
            for name in ("ast", "file"):
                both = 0
                for bug in {bug for bug, _ in cases}:
                    pair = [c for b2, c in cases if b2 == bug]
                    both += len(pair) == 2 and all(c["outcomes"][f"{signal}_{name}"]["top1_fault"] for c in pair)
                block[f"{signal}_{name}"]["bugs_correct_under_both_polarities"] = both
        out["regimes"][kind] = block
    return out


# ---------------------------------------------------------------- seal / verify
def input_paths():
    return [Path(__file__).resolve(), HERE / "__init__.py", HERE / "ranker.py", HERE / "workspace.py",
            HERE / "fetch.py", HERE / "tools/jsfacts.js", HERE / "tools/json_reporter.js",
            HERE / "tools/package.json", HERE / "tools/package-lock.json",
            ROOT / "eval/v11/common.py", DATA / "bugs.json", DATA / "provenance.json", DATA / "LICENSE",
            *sorted((DATA / "locks").glob("*.json"))]


def strip(payload):
    """Records exclude machine-specific paths: stacks are used for ranking, not stored."""
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--reexecute", action="store_true",
                        help="with --verify-only: fetch, install and re-execute everything (needs network, "
                             "git, Node and npm; compare under the recorded Node version)")
    parser.add_argument("--workdir", type=Path, default=workspace.default_workdir())
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--allow-dirty", action="store_true")
    args = parser.parse_args()
    if args.verify_only:
        manifest = common.check_manifest(RUN)
        payload = json.loads((RUN / "metrics.json").read_text())
        if (RUN / "summary.json").read_bytes() != common.encoded(summarize(payload)):
            raise ValueError("BugsJS summary regeneration mismatch")
        n = sum(len(b["cases"]) for b in payload["bugs"])
        message = f"Verified v11_bugsjs_express: {len(payload['bugs'])} bugs, {n} cases, summary regenerated"
        if args.reexecute:
            fresh = evaluate(args.workdir, args.jobs)
            if common.encoded(fresh) != (RUN / "metrics.json").read_bytes():
                raise ValueError(f"Re-execution differs (sealed under Node {manifest['node_version']}, "
                                 f"now {fresh['node_version']})")
            message += "; re-execution identical"
        print(message + ".")
        return
    payload = evaluate(args.workdir, args.jobs)
    outputs = {"metrics.json": common.encoded(payload), "summary.json": common.encoded(summarize(payload))}
    manifest = common.seal(RUN, outputs, input_paths(), command="python3 eval/bugsjs_v11/harness.py", seeds=[],
                           meta={"record_count": sum(len(b["cases"]) for b in payload["bugs"]),
                                 "node_version": payload["node_version"], "npm_version": workspace.npm_version(),
                                 "git_version": subprocess.check_output(["git", "--version"], text=True).strip(),
                                 "benchmark": "BugsJS express (MIT), pinned SHAs in data/bugsjs_express/bugs.json"},
                           allow_dirty=args.allow_dirty)
    print(f"Sealed {manifest['run_id']}: {manifest['record_count']} cases")


if __name__ == "__main__":
    main()
