from tools.import_smoke import check_modules


def test_import_smoke_reports_success_for_stdlib_module():
    report = check_modules(["json"])

    assert report["success"] is True
    assert report["results"][0]["module"] == "json"
    assert report["results"][0]["ok"] is True


def test_import_smoke_reports_failure_for_missing_module():
    report = check_modules(["module_that_should_not_exist_for_pymxsml_test"])

    assert report["success"] is False
    assert report["results"][0]["ok"] is False
    assert "ModuleNotFoundError" in report["results"][0]["error"]
