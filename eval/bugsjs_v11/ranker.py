"""JavaScript port of the function-level (AST) and file-level suspect rankers.

The scoring formulas, weights and PR-ID tie-break are those of
src/ssmq/blame_bench.py (rank_ast_stack_causal, rank_file_trivia_filtered,
_failing_test_context); only the language front end changes:

  Python (blame_bench)                     JavaScript (this port)
  ast.FunctionDef dumps differ             function source text (acorn node slice) differs,
                                           compared as a multiset per function name
  traceback 'File "..", line n, in f'      Node stack frames 'at X (path:line:col)'; the
                                           function is the innermost named function whose
                                           span contains the frame line in the executed tree
  depth = frame index, innermost last      same: each failure's frames are reversed to
                                           outermost-first and numbered with one running counter
  test functions named in FAIL/ERROR       mocha tests by full title (describe chain + it title)
  direct calls: bare names f()             bare names f() and member calls x.f(), mapped to
                                           functions defined in lib/
  one-hop calls from those functions       same
  no changed function -> 0.01              same; anonymous functions count as changed code
                                           but never as named symbols

Static facts come from tools/jsfacts.js (acorn 8.15.0, pinned in
tools/package-lock.json).
"""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

TOOLS = Path(__file__).resolve().parent / "tools"
ANON = "<anonymous>"
FRAME = re.compile(r"^\s*at (?:.*? \()?(.+?):(\d+):\d+\)?\s*$")


def facts(files):
    """{path: {'functions': [...], 'tests': [...], 'error'?}} for {path: source}."""
    out = subprocess.run(["node", str(TOOLS / "jsfacts.js")], input=json.dumps({"files": files}),
                         capture_output=True, text=True, check=True, timeout=300)
    return json.loads(out.stdout)


def changed_symbols(base_facts, new_facts):
    """Named functions whose source changed; {'<anonymous>'} if only anonymous code changed;
    {'<syntax>'} on a parse error; empty for changes outside every function."""
    if new_facts.get("error"):
        return {"<syntax>"}
    old = Counter((f["name"], f["text_sha1"]) for f in base_facts["functions"])
    new = Counter((f["name"], f["text_sha1"]) for f in new_facts["functions"])
    names = {name for (name, _), _ in ((old - new) + (new - old)).items()}
    return names


class Context:
    """Failing-test context shared by both rankers (mirror of _failing_test_context)."""

    def __init__(self, base_facts, executed_facts, failures, lib_prefix="lib/"):
        self.implicated_files, self.implicated_funcs = {}, {}
        depth = 0
        for failure in failures:
            frames = [m.groups() for m in map(FRAME.match, failure.get("stack", "").splitlines()) if m]
            for path, line in reversed(frames):
                depth += 1
                rel = next((p for p in executed_facts if path.replace("\\", "/").endswith("/" + p)), None)
                if rel is None or not rel.startswith(lib_prefix):
                    continue
                self.implicated_files[rel] = max(self.implicated_files.get(rel, 0.0), float(depth))
                spans = [f for f in executed_facts[rel]["functions"]
                         if f["start_line"] <= int(line) <= f["end_line"] and f["name"] != ANON]
                if spans:
                    inner = max(spans, key=lambda f: (f["start_line"], -f["end_line"]))
                    self.implicated_funcs[inner["name"]] = max(self.implicated_funcs.get(inner["name"], 0.0),
                                                               float(depth))
        func_to_file, func_calls = {}, {}
        for rel in sorted(base_facts):
            if not rel.startswith(lib_prefix):
                continue
            for f in base_facts[rel]["functions"]:
                if f["name"] != ANON:
                    func_to_file[f["name"]] = rel
                    func_calls[f["name"]] = set(f["calls"])
        failing = {f["full_title"] for f in failures}
        self.file_spec, self.func_spec = {}, {}
        for rel in sorted(base_facts):
            if rel.startswith(lib_prefix):
                continue
            for test in base_facts[rel]["tests"]:
                if test["full_title"] not in failing:
                    continue
                direct = {c for c in test["calls"] if c in func_to_file}
                direct_files = {func_to_file[c] for c in direct}
                reach = set(direct)
                for fn in list(direct):
                    reach.update(c for c in func_calls.get(fn, ()) if c in func_to_file)
                rfiles = {func_to_file[fn] for fn in reach}
                if rfiles:
                    fw = 1.0 / len(rfiles)
                    for rf in sorted(rfiles):
                        self.file_spec[rf] = self.file_spec.get(rf, 0.0) + (1.5 if rf in direct_files else 1.0) * fw
                if reach:
                    sw = 1.0 / len(reach)
                    for fn in sorted(reach):
                        self.func_spec[fn] = self.func_spec.get(fn, 0.0) + (1.5 if fn in direct else 1.0) * sw


def scores(prs, base_facts, pr_facts, context, use_functions):
    """prs: [(pr_id, {path: new_source})]; pr_facts: {pr_id: {path: facts}}."""
    out = {}
    for pr_id, files in prs:
        score = 0.0
        for rel in sorted(files):
            syms = changed_symbols(base_facts[rel], pr_facts[pr_id][rel])
            if not syms:
                score += 0.01
                continue
            score += 1.0
            if rel in context.implicated_files:
                score += 1.0 + 0.2 * context.implicated_files[rel]
            score += 2.0 * context.file_spec.get(rel, 0.0)
            if use_functions:
                for sym in sorted(syms):
                    if sym in context.implicated_funcs:
                        score += 4.0 + 0.5 * context.implicated_funcs[sym]
                    score += 10.0 * context.func_spec.get(sym, 0.0)
        out[pr_id] = score
    return out


def rank(score_map):
    return [pid for pid, _ in sorted(score_map.items(), key=lambda item: (-item[1], item[0]))]
