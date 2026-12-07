import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Regular expressions

    A **regular expression** is a small pattern language for finding text: "P, a dash, then
    four digits" is `P-\d{4}`. Python's `re` module searches with it, pulls out the parts
    you mark, and replaces what it finds. Write patterns as raw strings, `r"..."`, so the
    backslashes reach `re` untouched.
    """)
    return


@app.cell
def _():
    import re

    TEXT = (
        "Parcels P-0012 (3.75 acres, R-2) and P-0013 (0.4 acres, R-1) were split in 2024.\n"
        "P-0014 is 12 acres of AG land. Released as version 2.1.337 on 2026-12-07.\n"
        "Contact: lots@example.org, zoning C-2 pending."
    )
    EXAMPLES = {
        "parcel ids": r"P-\d{4}",
        "numbers with decimals": r"\d+(?:\.\d+)?",
        "a version, in three parts": r"(\d+)\.(\d+)\.(\d+)",
        "an ISO date, with named parts": r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})",
        "words before 'acres'": r"(\S+) acres",
    }
    return EXAMPLES, TEXT, re


@app.cell
def _(EXAMPLES, mo):
    example = mo.ui.dropdown(options=EXAMPLES, value="parcel ids", label="Example pattern")
    example
    return (example,)


@app.cell
def _(example, mo):
    pattern = mo.ui.text(value=example.value, label="Pattern", full_width=True)
    pattern
    return (pattern,)


@app.cell
def _(TEXT, mo, pattern, re):
    try:
        _compiled = re.compile(pattern.value)
        _rows = [
            {
                "found": _match.group(0),
                "at": _match.start(),
                "groups": ", ".join(map(str, _match.groups())) or "-",
                "named": ", ".join(f"{_k}={_v}" for _k, _v in _match.groupdict().items()) or "-",
            }
            for _match in _compiled.finditer(TEXT)
        ]
        _shown = mo.vstack(
            [
                mo.md(f"```text\n{TEXT}\n```"),
                mo.ui.table(_rows, selection=None) if _rows else mo.md("No match."),
            ]
        )
    except re.error as _error:
        _shown = mo.callout(mo.md(f"Not a valid pattern: `{_error}`"), kind="warn")
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The pieces

    | Piece | Matches |
    | --- | --- |
    | `\d` `\w` `\s` | a digit, a word character, a space or tab |
    | `\S` | anything but a space |
    | `.` | any character but a new line |
    | `+` `*` `?` | one or more, zero or more, zero or one of what comes before |
    | `{4}` `{2,3}` | exactly 4, from 2 to 3 |
    | `[A-Z]` `[^,]` | one of a set; anything not in the set |
    | `(...)` | a group you can pull out; `(?P<name>...)` names it; `(?:...)` only groups |
    | `^` `$` `\b` | start, end, a word boundary |
    | `\|` | either side |

    `re.search` finds the first match, `re.findall` all of them, `re.fullmatch` checks the
    whole text, and `re.sub` replaces matches.

    ## Try this

    Change `zoning_pattern` below so it finds the three zoning codes made of a capital
    letter, a dash and one digit: `R-2`, `R-1` and `C-2`. Make sure it does not also find
    the start of the parcel ids, such as `P-0` in `P-0012`. Hint: `\b` marks the edge of a
    word.
    """)
    return


@app.cell
def _():
    zoning_pattern = r"R-\d"
    return (zoning_pattern,)


@app.cell
def _(TEXT, mo, re, zoning_pattern):
    try:
        _found = re.findall(zoning_pattern, TEXT)
    except re.error:
        _found = []
    if _found == ["R-2", "R-1", "C-2"]:
        _message = mo.callout(mo.md(f"Right: `{_found}`"), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`re.findall` gives `{_found}`. Wanted `['R-2', 'R-1', 'C-2']`."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Reach for string methods first: `.startswith()`, `.split()` and `in` are easier to
      read. Use a regular expression when the text has a shape, such as ids and dates.
    - Use `re.fullmatch` to check that a whole value has the right shape.
    - Test each pattern on the tricky cases too, not just the easy ones.
    """)
    return


if __name__ == "__main__":
    app.run()
