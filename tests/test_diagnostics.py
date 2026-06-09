from pathlib import Path


def test_diagnostics_prefers_explicit_library_path(monkeypatch, tmp_path):
    lib = tmp_path / "libmxsml.so"
    lib.write_text("", encoding="utf-8")
    monkeypatch.setenv("MXSML_LIBRARY_PATH", str(lib))
    monkeypatch.delenv("LD_LIBRARY_PATH", raising=False)

    from pymxsml.diagnostics import find_mxsml_library

    assert find_mxsml_library() == str(lib)


def test_diagnostics_expands_ld_library_path(monkeypatch, tmp_path):
    lib_dir = tmp_path / "lib"
    lib_dir.mkdir()
    (lib_dir / "libmxsml.so").write_text("", encoding="utf-8")
    monkeypatch.delenv("MXSML_LIBRARY_PATH", raising=False)
    monkeypatch.setenv("LD_LIBRARY_PATH", str(lib_dir))

    from pymxsml.diagnostics import build_diagnostic_report

    report = build_diagnostic_report()
    assert report["library_found"] is True
    assert Path(report["selected_library"]).name == "libmxsml.so"
