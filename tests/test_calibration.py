"""Unit tests for the pre-registered calibration: decision-tree nodes, artefact matching, estimators, kappa and the
estimator harness's refusal to seal without human labels. No network access."""
from __future__ import annotations

import copy
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from eval.calibration import rules, stats  # noqa: E402
from eval.calibration.common import CLASSES, PROTOCOL  # noqa: E402


def job(name="test (ubuntu)", step="Run tests", conclusion="failure", excerpt=(), annotations=()):
    return {"workflow": "CI", "name": name, "first_failed_step": step, "conclusion": conclusion,
            "excerpt": list(excerpt), "annotations": list(annotations)}


def base(**kw):
    f = {"runs_found": True, "any_run_bad": True, "bad_run_conclusions": ["failure"],
         "failing_jobs": [job(excerpt=["error: snapshot mismatch in tests/testsuite/build.rs"])],
         "artefacts": ["tests/testsuite/build.rs"], "pr_files": ["src/cargo/core/compiler.rs"],
         "head_changed_before_next": False, "readmitted": True, "reproduced_same_head": False,
         "same_head_later_passed": False, "same_head_attempt_signatures": [], "base_delta_files": None,
         "own_ci": [{"name": "test (ubuntu)", "conclusion": "success"}], "fix_files": [], "stale_resolution": False,
         "stale_comment": None, "candidates": [], "compare_files": [], "concurrent_same_signature": []}
    f.update(kw)
    return f


class Matching(unittest.TestCase):
    def test_normalize_and_extract(self):
        arts = rules.artefacts(["  --> /home/runner/work/cargo/cargo/src/cargo/util/x.rs:12:5",
                                "D:\\a\\cargo\\cargo\\tests\\testsuite\\fix.rs:3", "see https://example.com/a.js"],
                               [".github"], "cargo")
        self.assertIn("src/cargo/util/x.rs", arts)
        self.assertIn("tests/testsuite/fix.rs", arts)
        self.assertFalse(any(a.startswith("http") or "example.com" in a for a in arts))

    def test_path_match(self):
        self.assertTrue(rules.path_match("tests/baselines/reference/a.types", "tests/baselines/reference/a.types"))
        self.assertTrue(rules.path_match("reference/a.types", "tests/baselines/reference/a.types"))
        self.assertTrue(rules.path_match("a.types", "tests/baselines/reference/a.types"))
        self.assertFalse(rules.path_match("mod.rs", "src/core/mod.rs"))  # generic base name
        self.assertFalse(rules.path_match("ference/a.types", "tests/baselines/reference/a.types"))

    def test_docs_only(self):
        self.assertTrue(rules.docs_only(["README.md", "docs/guide/intro.rst"]))
        self.assertFalse(rules.docs_only(["README.md", "src/lib.rs"]))
        self.assertFalse(rules.docs_only([]))


class Nodes(unittest.TestCase):
    def test_n0_no_run(self):
        self.assertEqual(rules.classify(base(runs_found=False))["node"], "N0")
        self.assertEqual(rules.classify(base(failing_jobs=[], any_run_bad=False))["class"], "unknown")

    def test_n1_infra_regex_setup_cancel_aggregator(self):
        for j in (job(excerpt=["npm ERR! network read ECONNRESET"]), job(step="Install dependencies"),
                  job(conclusion="cancelled", step=None)):
            c = rules.classify(base(failing_jobs=[j]))
            self.assertEqual((c["class"], c["node"]), ("infra_flake", "N1"), j)
        c = rules.classify(base(failing_jobs=[job(name="required", step="Check")]))
        self.assertEqual(c["node"], "N1")
        # an infra job alongside a real test failure is not infra
        c = rules.classify(base(failing_jobs=[job(excerpt=["ECONNRESET"]), job(name="unit", excerpt=["assertion failed"])],
                                own_ci=[]))
        self.assertNotEqual(c["node"], "N1")

    def test_n1_run_bad_without_jobs(self):
        c = rules.classify(base(failing_jobs=[], bad_run_conclusions=["cancelled"]))
        self.assertEqual(c["node"], "N1")

    def test_n2_docs_only(self):
        c = rules.classify(base(pr_files=["docs/a.md"]))
        self.assertEqual((c["class"], c["node"]), ("base_env", "N2"))
        c = rules.classify(base(pr_files=["docs/a.md"], failing_jobs=[job(name="linkcheck")]))
        self.assertNotEqual(c["node"], "N2")

    def test_n3_concurrent_unrelated(self):
        conc = [{"pr": 9, "signature": "CI | test | Run tests", "unrelated": True}]
        self.assertEqual(rules.classify(base(concurrent_same_signature=conc))["node"], "N3")
        self.assertNotEqual(rules.classify(base(concurrent_same_signature=conc, head_changed_before_next=True))["node"], "N3")
        conc[0]["unrelated"] = False
        self.assertNotEqual(rules.classify(base(concurrent_same_signature=conc))["node"], "N3")

    def test_n4_non_reproduction(self):
        c = rules.classify(base(same_head_later_passed=True, base_delta_files=["src/other.rs"]))
        self.assertEqual((c["class"], c["node"]), ("infra_flake", "N4"))
        # the base delta touched the error-named artefact: not a flake
        c = rules.classify(base(same_head_later_passed=True, base_delta_files=["tests/testsuite/build.rs"]))
        self.assertNotEqual(c["node"], "N4")
        # base delta unknown while artefacts exist: N4a does not hold
        self.assertNotEqual(rules.classify(base(same_head_later_passed=True))["node"], "N4")
        # disjoint signatures on repeated same-head attempts
        c = rules.classify(base(same_head_attempt_signatures=[["a"], ["b"]]))
        self.assertEqual(c["node"], "N4")
        # reproduction blocks N4
        self.assertNotEqual(rules.classify(base(same_head_later_passed=True, base_delta_files=[],
                                                reproduced_same_head=True))["node"], "N4")

    def test_n5_interaction_partner_by_artefact_and_fix(self):
        cands = [{"pr": 101, "kind": "landed", "landed_at": "2026-09-02T00:00:00Z", "files": ["tests/testsuite/build.rs"]},
                 {"pr": 102, "kind": "landed", "landed_at": "2026-09-01T00:00:00Z", "files": ["src/x.rs"]}]
        c = rules.classify(base(reproduced_same_head=True, candidates=cands))
        self.assertEqual((c["class"], c["node"], c["partner"], c["partner_kind"]),
                         ("interaction_landed", "N5", 101, "landed"))
        # partner through the fix files, tie broken by earliest landing
        cands2 = [{"pr": 7, "kind": "landed", "landed_at": "2026-09-03T00:00:00Z", "files": ["snap/a.snap"]},
                  {"pr": 5, "kind": "landed", "landed_at": "2026-09-02T00:00:00Z", "files": ["snap/a.snap"]}]
        c = rules.classify(base(artefacts=[], head_changed_before_next=True, fix_files=["snap/a.snap"], candidates=cands2))
        self.assertEqual(c["partner"], 5)
        # in-flight partner
        c = rules.classify(base(reproduced_same_head=True,
                                candidates=[{"pr": 3, "kind": "in_flight", "landed_at": None,
                                             "files": ["tests/testsuite/build.rs"]}]))
        self.assertEqual(c["partner_kind"], "in_flight")

    def test_n5_unidentified_routes(self):
        c = rules.classify(base(reproduced_same_head=True, compare_files=["tests/testsuite/build.rs"]))
        self.assertEqual((c["class"], c["partner"], c["partner_kind"]), ("interaction_landed", None, "unidentified"))
        c = rules.classify(base(artefacts=[], head_changed_before_next=True, stale_resolution=True,
                                stale_comment="needs a merge from main and baseline reaccept"))
        self.assertEqual((c["class"], c["partner_kind"]), ("interaction_landed", "unidentified"))
        # stale comment without a merge/rebase follow-up is not enough
        c = rules.classify(base(artefacts=[], head_changed_before_next=True, stale_comment="rebase please"))
        self.assertNotEqual(c["class"], "interaction_landed")

    def test_n5_requires_own_ci_and_determinism(self):
        cands = [{"pr": 101, "kind": "landed", "landed_at": "x", "files": ["tests/testsuite/build.rs"]}]
        own_fail = [{"name": "test (ubuntu)", "conclusion": "failure"}]
        c = rules.classify(base(reproduced_same_head=True, candidates=cands, own_ci=own_fail))
        self.assertEqual((c["class"], c["node"]), ("own_defect", "N6"))
        # not deterministic: re-admitted with the same head, no reproduction, no change
        c = rules.classify(base(candidates=cands))
        self.assertNotEqual(c["class"], "interaction_landed")
        # never re-admitted counts as deterministic
        c = rules.classify(base(candidates=cands, readmitted=False))
        self.assertEqual(c["class"], "interaction_landed")

    def test_n6_own_defect_and_n7(self):
        c = rules.classify(base(artefacts=[], head_changed_before_next=True, fix_files=["src/cargo/core/compiler.rs"]))
        self.assertEqual((c["class"], c["node"]), ("own_defect", "N6"))
        c = rules.classify(base(artefacts=[], head_changed_before_next=True, fix_files=["tests/testsuite/build.rs"]))
        self.assertEqual((c["class"], c["node"]), ("unknown", "N7"))

    def test_order_infra_before_interaction(self):
        cands = [{"pr": 1, "kind": "landed", "landed_at": "x", "files": ["tests/testsuite/build.rs"]}]
        c = rules.classify(base(failing_jobs=[job(excerpt=["ETIMEDOUT tests/testsuite/build.rs"])],
                                reproduced_same_head=True, candidates=cands))
        self.assertEqual(c["node"], "N1")

    def test_classes_frozen(self):
        self.assertEqual(CLASSES, ("infra_flake", "own_defect", "interaction_landed", "base_env", "unknown"))
        self.assertEqual(PROTOCOL["decision_tree"]["order"][0], "N0_no_failing_run")


class Estimators(unittest.TestCase):
    def test_clopper_pearson_known(self):
        lo, hi = stats.clopper_pearson(7, 297)  # feasibility study: 0.95%-4.80%
        self.assertAlmostEqual(lo, 0.009527, places=5)
        self.assertAlmostEqual(hi, 0.047956, places=5)
        self.assertEqual(stats.clopper_pearson(0, 10)[0], 0.0)
        self.assertAlmostEqual(stats.clopper_pearson(0, 10)[1], 1 - 0.025 ** 0.1, places=9)
        self.assertEqual(stats.clopper_pearson(10, 10)[1], 1.0)

    def test_wilson(self):
        lo, hi = stats.wilson(10, 100)
        self.assertAlmostEqual(lo, 0.05522, places=4)
        self.assertAlmostEqual(hi, 0.17437, places=4)

    def test_garwood(self):
        lo, hi = stats.garwood(7)
        self.assertAlmostEqual(lo, 2.8143, places=3)
        self.assertAlmostEqual(hi, 14.4227, places=3)
        self.assertAlmostEqual(stats.garwood(0)[1], -math.log(0.025), places=6)

    def test_pair_rate(self):
        r = stats.pair_rate(4, 4112)
        self.assertAlmostEqual(r["rate"], 4 / 4112)
        self.assertLess(r["garwood95"][0], r["rate"])
        self.assertGreater(r["garwood95"][1], r["rate"])

    def test_chi2_pvalue_and_heterogeneity(self):
        self.assertAlmostEqual(stats.gammaincc(1.0, 3.0), math.exp(-3.0), places=12)
        self.assertAlmostEqual(stats.gammaincc(0.5, 3.841458820694124 / 2), 0.05, places=9)
        h = stats.heterogeneity([4, 3], [202, 95])
        self.assertEqual(h["df"], 1)
        self.assertGreater(h["p_value"], 0.4)
        self.assertEqual(h["I2"], 0.0)
        self.assertEqual(h["random_effects"]["continuity_correction"], 0.0)
        h0 = stats.heterogeneity([0, 3, 9], [100, 100, 100])
        self.assertEqual(h0["random_effects"]["continuity_correction"], 0.5)
        self.assertGreater(h0["I2"], 0.0)

    def test_simulator_mapping_matches_feasibility(self):
        q, fe, n = 4 / 202, 0.9239373601789709, 150  # feasibility study Table, TypeScript nominal: 2.9e-4
        self.assertAlmostEqual(2 * q / (fe * (n - 1)), 2.877e-4, places=6)

    def test_kappa(self):
        self.assertEqual(stats.cohen_kappa(list("abc"), list("abc"), "abc"), 1.0)
        self.assertAlmostEqual(stats.cohen_kappa(list("aabbc"), list("aabcc"), "abc"), 0.70588, places=4)
        self.assertIsNone(stats.cohen_kappa(list("aa"), list("aa"), "ab"))
        b1 = stats.kappa_bootstrap(list("aabbcabc"), list("aabccabc"), "abc", 200, 7)
        b2 = stats.kappa_bootstrap(list("aabbcabc"), list("aabccabc"), "abc", 200, 7)
        self.assertEqual(b1, b2)


class Harness(unittest.TestCase):
    def test_refuses_empty_human_columns(self):
        from eval.calibration import estimate
        row = {"record_id": "x", "annotator_A_class": "infra_flake", "annotator_B_class": "", "adjudicated_class": ""}
        with self.assertRaises(SystemExit):
            estimate.check_human([row])
        row2 = dict(row, annotator_B_class="infra_flake", adjudicated_class="flaky")
        with self.assertRaises(SystemExit):
            estimate.check_human([row2])
        estimate.check_human([dict(row, annotator_B_class="unknown", adjudicated_class="unknown")])

    def test_provisional_refuses_runs_dir(self):
        import subprocess
        out = subprocess.run([sys.executable, str(ROOT / "eval/calibration/estimate.py"), "--provisional", "--out",
                              str(ROOT / "runs" / "x_provisional")], capture_output=True, text=True, cwd=ROOT)
        self.assertNotEqual(out.returncode, 0)
        self.assertFalse((ROOT / "runs" / "x_provisional").exists())

    def test_det_gzip_roundtrip(self):
        import gzip
        from eval.calibration.gh import det_gzip
        blob = det_gzip(b"abc" * 100)
        self.assertEqual(gzip.decompress(blob), b"abc" * 100)
        self.assertEqual(blob[:10], b"\x1f\x8b\x08\x00\x00\x00\x00\x00\x02\xff")


if __name__ == "__main__":
    unittest.main()
