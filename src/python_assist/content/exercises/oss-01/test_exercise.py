"""Checks for exercise oss-01. Each docstring says, in plain words, what is expected."""

from names import import_name, is_valid, normalize


def test_valid_names():
    """parcel-tools, Parcel_Tools, a single letter and python3.14-notes are valid."""
    for name in ("parcel-tools", "Parcel_Tools", "a", "python3.14-notes"):
        assert is_valid(name), name


def test_invalid_names():
    """Names with spaces, an edge dash or dot, or nothing at all are not valid."""
    for name in ("parcel tools", "-parcel", "parcel.", "", "parcel/tools"):
        assert not is_valid(name), name


def test_normalize():
    """Parcel_Tools, parcel.tools and PARCEL--tools all normalize to parcel-tools."""
    for name in ("Parcel_Tools", "parcel.tools", "PARCEL--tools"):
        assert normalize(name) == "parcel-tools", name


def test_import_name():
    """parcel-tools gives parcel_tools, and Parcel--Tools gives parcel_tools too."""
    assert import_name("parcel-tools") == "parcel_tools"
    assert import_name("Parcel--Tools") == "parcel_tools"
    assert import_name("python-assist") == "python_assist"
