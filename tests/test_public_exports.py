def test_top_level_package_exports_core_api():
    import pymxsml

    assert hasattr(pymxsml, "mxSmlInit")
    assert hasattr(pymxsml, "mxSmlGetDeviceCount")
    assert hasattr(pymxsml, "MXSMLError")
