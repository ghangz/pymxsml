import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from error_catalog import build


class ErrorCatalogTest(unittest.TestCase):
    def test_collects_primary_and_extension_errors(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            package = root / "pymxsml"
            package.mkdir()
            (package / "mxsml.py").write_text("MXSML_ERROR_FAILURE = 1\n", encoding="utf-8")
            (package / "mxsml_extension.py").write_text("MXSMLEX_ERROR_TIMEOUT = 10\n", encoding="utf-8")

            report = build(root)

        self.assertEqual(report["primary_count"], 1)
        self.assertEqual(report["extension_count"], 1)


if __name__ == "__main__":
    unittest.main()
