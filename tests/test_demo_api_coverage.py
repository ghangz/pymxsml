import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from demo_api_coverage import build


class DemoAPICoverageTest(unittest.TestCase):
    def test_collects_demo_calls(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            demo = root / "demo"
            demo.mkdir()
            (demo / "mxsml_demo.py").write_text("mxSmlInit()\nmxSmlGetDeviceCount()\n", encoding="utf-8")

            report = build(root)

        self.assertEqual(report["demo_count"], 1)
        self.assertEqual(report["covered_call_count"], 2)


if __name__ == "__main__":
    unittest.main()
