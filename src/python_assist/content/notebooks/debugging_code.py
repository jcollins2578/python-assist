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
    # Debugging

    Debugging is a method, not luck: make the failure happen on purpose, read the traceback,
    shrink the input until only the cause is left, check what you assumed, fix it, and add a
    test so it cannot come back. Below, `average_acres` fails on one row out of twelve. Find
    it by halving the range of rows.
    """)
    return


@app.cell
def _():
    import traceback

    ROWS = [
        {"parcel_id": "P-01", "acres": "1.5"},
        {"parcel_id": "P-02", "acres": "2.25"},
        {"parcel_id": "P-03", "acres": "0.4"},
        {"parcel_id": "P-04", "acres": "3"},
        {"parcel_id": "P-05", "acres": "12"},
        {"parcel_id": "P-06", "acres": "0.85"},
        {"parcel_id": "P-07", "acres": ""},
        {"parcel_id": "P-08", "acres": "4.1"},
        {"parcel_id": "P-09", "acres": "2"},
        {"parcel_id": "P-10", "acres": "0.6"},
        {"parcel_id": "P-11", "acres": "1.1"},
        {"parcel_id": "P-12", "acres": "5"},
    ]

    def last_line(error: BaseException) -> str:
        """The last line of a traceback: the error and its message."""
        return traceback.format_exception_only(error)[-1].strip()

    return ROWS, last_line, traceback


@app.cell
def _():
    def average_acres(rows: list[dict]) -> float:
        """The average of the acres column."""
        total = sum(float(row["acres"]) for row in rows)
        return total / len(rows)

    return (average_acres,)


@app.cell
def _(ROWS, mo):
    first = mo.ui.slider(1, len(ROWS), value=1, label="First row")
    last = mo.ui.slider(1, len(ROWS), value=len(ROWS), label="Last row")
    mo.hstack([first, last], justify="start")
    return first, last


@app.cell
def _(ROWS, average_acres, first, last, last_line, mo):
    _chosen = ROWS[first.value - 1 : last.value]
    _ids = f"{_chosen[0]['parcel_id']} to {_chosen[-1]['parcel_id']}" if _chosen else "none"
    try:
        _shown = mo.callout(
            mo.md(f"Rows {_ids}: average **{average_acres(_chosen):.2f}** acres. No error here."),
            kind="success",
        )
    except Exception as _error:
        _shown = mo.callout(mo.md(f"Rows {_ids} fail: `{last_line(_error)}`"), kind="danger")
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Halve the range each time and keep the half that still fails: twelve rows take at most
    four tries. The message says `could not convert string to float: ''`, so the culprit is
    an empty cell. Now try the range with no rows at all: a second bug.

    ## Two errors in one traceback

    When code catches an error and raises another, Python shows both. The wording between
    them tells you how they are related.
    """)
    return


@app.cell
def _(last_line, mo):
    def read(text: str) -> float:
        try:
            return float(text)
        except ValueError as error:
            raise ValueError(f"bad acreage {text!r}") from error

    try:
        read("n/a")
    except ValueError as _error:
        _text = (
            f"{last_line(_error.__cause__)}\n\n"
            "The above exception was the direct cause of the following exception:\n\n"
            f"{last_line(_error)}"
        )
    mo.md(
        "With `raise ... from error`, Python prints both errors, the first as the cause "
        f"(the `File` lines are left out here):\n\n```text\n{_text}\n```\n\nWithout `from`, it "
        "says *During handling of the above exception, another exception occurred* instead, "
        "which usually means a bug in the `except` block itself."
    )
    return (read,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Stepping through a script

    Put `breakpoint()` on the line where you want to stop, and run the script with
    `uv run python script.py`; or start any script stopped at its first line with
    `uv run python -m pdb script.py`. At the `(Pdb)` prompt:

    | Type | To |
    | --- | --- |
    | `n` | run the next line |
    | `s` | step into the function on this line |
    | `p total` | print a value |
    | `l` | list the code around this line |
    | `w` | show where you are: the call stack |
    | `c` | carry on until the next breakpoint |
    | `q` | quit |

    VS Code does the same with a click in the margin and F5, if you prefer buttons.

    ## Try this

    Fix `average_acres` above so it skips rows whose acres are empty, and gives `0.0` when
    there are no rows to average. Then move both sliders across the whole range again.
    """)
    return


@app.cell
def _(ROWS, average_acres, mo):
    try:
        _all = average_acres(ROWS)
        _none = average_acres([])
        _fixed = abs(_all - (32.8 / 11)) < 0.001 and _none == 0.0
    except Exception:
        _fixed = False
    if _fixed:
        _message = mo.callout(mo.md("Right: both bugs are fixed."), kind="success")
    else:
        _message = mo.callout(
            mo.md("Not yet: skip the empty acres, and return 0.0 when nothing is left."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Reproduce first: a failing test is the best way to pin a bug down.
    - When asking Claude Code for help, give it the whole traceback and the input that
      fails, and ask what the last line means before asking for a fix.
    - After the fix, keep the failing test: it makes sure the bug stays fixed.
    """)
    return


if __name__ == "__main__":
    app.run()
