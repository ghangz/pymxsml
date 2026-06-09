import unittest

from tools.import_smoke import check_modules


class ImportSmokeTest(unittest.TestCase):
    def test_import_smoke_reports_success_for_stdlib_module(self):
        report = check_modules(["json"])

        self.assertIs(report["success"], True)
        self.assertEqual(report["results"][0]["module"], "json")
        self.assertIs(report["results"][0]["ok"], True)

    def test_import_smoke_reports_failure_for_missing_module(self):
        report = check_modules(["module_that_should_not_exist_for_pymxsml_test"])

        self.assertIs(report["success"], False)
        self.assertIs(report["results"][0]["ok"], False)
        self.assertIn("ModuleNotFoundError", report["results"][0]["error"])


if __name__ == "__main__":
    unittest.main()
