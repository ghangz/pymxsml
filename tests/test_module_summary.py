import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from module_summary import build


class ModuleSummaryTest(unittest.TestCase):
    def test_summarizes_python_modules(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            package = root / "pymxsml"
            package.mkdir()
            (package / "demo.py").write_text(
                "CONST_VALUE = 1\nclass Device: pass\ndef probe():\n    return 1\n",
                encoding="utf-8",
            )

            report = build(root)

        self.assertEqual(report["module_count"], 1)
        self.assertEqual(report["modules"][0]["class_count"], 1)


if __name__ == "__main__":
    unittest.main()
