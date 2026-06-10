import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from library_path_audit import build


class LibraryPathAuditTest(unittest.TestCase):
    def test_reports_undocumented_paths(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            package = root / "pymxsml"
            package.mkdir()
            (package / "mxsml.py").write_text(
                'paths = ["/opt/maca/lib/libmxsml.so", "/opt/mxdriver/lib/libmxsml.so"]\n',
                encoding="utf-8",
            )
            (root / "README.md").write_text('"/opt/maca/lib/libmxsml.so"\n', encoding="utf-8")

            report = build(root)

        self.assertEqual(report["code_path_count"], 2)
        self.assertEqual(report["undocumented_paths"], ["/opt/mxdriver/lib/libmxsml.so"])


if __name__ == "__main__":
    unittest.main()
