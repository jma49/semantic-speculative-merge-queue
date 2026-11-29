"""Unit checks for the BugsJS harness: line-edit merging and the JavaScript ranker port."""
import shutil
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from eval.bugsjs_v11 import harness, ranker  # noqa: E402

HAVE_PARSER = shutil.which("node") is not None and (ranker.TOOLS / "node_modules/acorn/package.json").exists()

BASE = """'use strict';
var res = module.exports = {};
res.send = function send(body) {
  var len = body.length;
  return helper(len);
};
function helper(n) {
  return n + 1;
}
res.json = function json(obj) {
  return res.send(JSON.stringify(obj));
};
"""


class MergeTest(unittest.TestCase):
    def test_disjoint_edits_combine(self):
        a = BASE.replace("return n + 1;", "return n + 2;")
        b = BASE.replace("res.json = function json(obj) {", "res.json = function json(obj) {\n  void 0;")
        merged = harness.merge(BASE, [a, b])
        self.assertIn("return n + 2;", merged)
        self.assertIn("  void 0;", merged)

    def test_overlapping_edits_refuse(self):
        a = BASE.replace("return n + 1;", "return n + 2;")
        b = BASE.replace("return n + 1;", "return n - 1;")
        with self.assertRaises(ValueError):
            harness.merge(BASE, [a, b])


@unittest.skipUnless(HAVE_PARSER, "node and eval/bugsjs_v11/tools/node_modules (npm ci) required")
class RankerTest(unittest.TestCase):
    def test_changed_symbols_and_neutral_edit(self):
        facts = ranker.facts({"lib/r.js": BASE})["lib/r.js"]
        names = [f["name"] for f in facts["functions"]]
        self.assertEqual(names, ["send", "helper", "json"])
        fault = BASE.replace("return n + 1;", "return n + 2;")
        self.assertEqual(ranker.changed_symbols(facts, ranker.facts({"lib/r.js": fault})["lib/r.js"]), {"helper"})
        target = harness.named_functions(facts)[2]
        neutral = harness.neutral_edit(BASE, target)
        self.assertEqual(ranker.changed_symbols(facts, ranker.facts({"lib/r.js": neutral})["lib/r.js"]), {"json"})

    def test_function_term_breaks_cofile_tie(self):
        test_src = "describe('res', function(){ it('sends', function(){ res.send('x'); }); });\n"
        base_files = {"lib/r.js": BASE, "test/r.js": test_src}
        base_facts = ranker.facts(base_files)
        fault = {"lib/r.js": BASE.replace("return n + 1;", "return n + 2;")}
        neutral = {"lib/r.js": harness.neutral_edit(BASE, harness.named_functions(base_facts["lib/r.js"])[2])}
        prs = [("z", fault), ("a", neutral)]          # neutral wins the lexicographic tie-break
        pr_facts = {pid: ranker.facts(files) for pid, files in prs}
        failures = [{"full_title": "res sends",
                     "stack": "Error: boom\n    at helper (/w/lib/r.js:8:3)\n    at send (/w/lib/r.js:5:10)"}]
        executed = ranker.facts({**base_files, **harness.combine(base_files, prs)})
        context = ranker.Context(base_facts, executed, failures)
        self.assertEqual(ranker.rank(ranker.scores(prs, base_facts, pr_facts, context, True))[0], "z")
        file_scores = ranker.scores(prs, base_facts, pr_facts, context, False)
        self.assertEqual(file_scores["a"], file_scores["z"])
        self.assertEqual(ranker.rank(file_scores)[0], "a")


if __name__ == "__main__":
    unittest.main()
