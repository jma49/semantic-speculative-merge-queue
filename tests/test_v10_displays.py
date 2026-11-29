"""Formatting, statistics and manuscript-lineage guards of the candidate-tree display exporter."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import export_v10_displays as ex  # noqa: E402


class FormattingTest(unittest.TestCase):
    def test_signed_and_plain(self):
        self.assertEqual(ex.signed(52.24), "+52.2")
        self.assertEqual(ex.signed(-40.04), "\\ensuremath{-}40.0")
        self.assertEqual(ex.signed(-0.04), "0.0")
        self.assertEqual(ex.plain(-1.5), "\\ensuremath{-}1.5")

    def test_pvalue_relation(self):
        self.assertEqual(ex.pval(0.0004), "{<}0.001")
        self.assertEqual(ex.pval(0.0026), "{=}0.003")
        self.assertEqual(ex.pval(0.25), "{=}0.25")

    def test_sign_test_matches_reviewed_git_streams(self):
        # Three negative streams and seventeen ties give p = 0.25.
        self.assertEqual(ex.sign_test([-4, -2, -2] + [0] * 17), (0, 3, 17, 0.25))
        self.assertEqual(ex.sign_test([0, 0]), (0, 0, 2, 1.0))


class LineageTest(unittest.TestCase):
    def _copy_paper(self, tmp):
        dest = Path(tmp)
        shutil.copytree(ROOT / "paper/sections", dest / "paper/sections")
        shutil.copytree(ROOT / "paper/generated", dest / "paper/generated")
        shutil.copy(ROOT / "paper/main.tex", dest / "paper/main.tex")
        return dest

    def test_current_manuscript_passes(self):
        ex.check_manuscript(ROOT)

    def test_hand_typed_percentage_and_unknown_macro_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._copy_paper(tmp)
            target = root / "paper/sections/05_results.tex"
            target.write_text(target.read_text() + "\nWe saw 12.5\\% fewer tests and \\MadeUpNumber{}.\n")
            with self.assertRaises(SystemExit) as caught:
                ex.check_manuscript(root)
            self.assertIn("raw percentage", str(caught.exception))
            self.assertIn("MadeUpNumber", str(caught.exception))

    def test_macro_names_are_latex_safe(self):
        text = (ROOT / "paper/generated/v10.tex").read_text()
        for line in text.splitlines()[1:]:
            name = line.split("{\\", 1)[1].split("}", 1)[0]
            self.assertTrue(name.isalpha(), name)


if __name__ == "__main__":
    unittest.main()
