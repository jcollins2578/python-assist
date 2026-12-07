"""Checks for exercise oss-10. Each docstring says, in plain words, what is expected."""

from pathlib import Path

import pytest
from release_notes import latest, notes, versions

HERE = Path(__file__).parent


def changelog() -> str:
    return (HERE / "example-changelog.md").read_text(encoding="utf-8")


def test_versions_in_order():
    """versions gives ["0.3.0", "0.2.1", "0.2.0", "0.1.0"], skipping Unreleased."""
    assert versions(changelog()) == ["0.3.0", "0.2.1", "0.2.0", "0.1.0"]


def test_the_latest_version():
    """latest gives "0.3.0"."""
    assert latest(changelog()) == "0.3.0"


def test_notes_for_a_version():
    """notes for 0.3.0 gives its two lines, with no blank lines around them."""
    assert notes(changelog(), "0.3.0") == (
        "- `--hectares` shows every area in hectares.\n- Reports can be saved as Excel workbooks."
    )


def test_notes_for_a_bracketed_heading():
    """notes for 0.2.0, written as ## [0.2.0] - 2026-11-20, gives its one line."""
    assert notes(changelog(), "0.2.0") == "- `parcel-tools report` prints acres by zoning."


def test_notes_for_the_last_section():
    """notes for 0.1.0, the last section in the file, gives "- First version."."""
    assert notes(changelog(), "0.1.0") == "- First version."


def test_a_missing_version():
    """notes for 9.9.9 raises ValueError, and its message names 9.9.9."""
    with pytest.raises(ValueError, match="9.9.9"):
        notes(changelog(), "9.9.9")
