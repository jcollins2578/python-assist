"""Checks for exercise oss-05. Each docstring says, in plain words, what is expected."""

from readme_check import first_sentence, headings, missing_sections

README = """# parcel-tools

Totals parcel areas by zoning for county planners. It reads CSV and Excel files.

## Install

```powershell
# you need uv first
git clone https://example.org/parcel-tools
uv sync
```

## Use

#notaheading, because there is no space after the hash.

### Options

## license
"""


def test_headings_skip_code():
    """headings finds the five headings, and skips the comment in the code block."""
    assert headings(README) == [
        (1, "parcel-tools"),
        (2, "Install"),
        (2, "Use"),
        (3, "Options"),
        (2, "license"),
    ]


def test_nothing_missing():
    """With Install, Use and license (in any case), no required section is missing."""
    assert missing_sections(README) == []


def test_missing_sections_in_order():
    """A README with only a Use section is missing Install and License."""
    assert missing_sections("# x\n\n## Use\n") == ["Install", "License"]
    assert missing_sections("# x\n", required=("Contributing",)) == ["Contributing"]


def test_first_sentence():
    """The first sentence is "Totals parcel areas by zoning for county planners."."""
    assert first_sentence(README) == "Totals parcel areas by zoning for county planners."


def test_first_sentence_without_a_full_stop():
    """A first line with no full stop is returned whole."""
    assert first_sentence("# x\n\nA tool for parcels\n") == "A tool for parcels"
