import json


def test_diag_cli_outputs_json(monkeypatch, capsys, tmp_path):
    lib = tmp_path / "libmxsml.so"
    lib.write_text("", encoding="utf-8")
    monkeypatch.setenv("MXSML_LIBRARY_PATH", str(lib))

    from pymxsml.diagnostics import main

    assert main([]) == 0
    output = json.loads(capsys.readouterr().out)
    assert output["library_found"] is True
    assert output["selected_library"] == str(lib)
