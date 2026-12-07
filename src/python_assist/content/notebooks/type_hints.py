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
    # Type hints

    A **type hint** says what a function expects and what it gives back:
    `def area(acres: float) -> float`. Python itself does not check them when the code runs.
    Your editor and a type checker do, before it runs, and they catch a whole kind of mistake
    early. Hints also tell Claude Code, and the next person, how to call your code.
    """)
    return


@app.cell
def _():
    import inspect
    from collections.abc import Callable, Iterable
    from typing import Literal, TypedDict, get_type_hints

    class Parcel(TypedDict):
        parcel_id: str
        acres: float
        zoning: str | None

    def total_area(
        parcels: Iterable[Parcel],
        unit: Literal["acres", "square feet"] = "acres",
        rounding: Callable[[float], float] = round,
    ) -> float:
        """The total area of the parcels, in the unit asked for."""
        total = sum(parcel["acres"] for parcel in parcels)
        return rounding(total * 43_560 if unit == "square feet" else total)

    return Callable, Iterable, Literal, Parcel, TypedDict, get_type_hints, inspect, total_area


@app.cell
def _(get_type_hints, mo, total_area):
    import re as _re

    _lines = ["| Name | Hint |", "| --- | --- |"]
    for _name, _hint in get_type_hints(total_area).items():
        # Leave out module names: collections.abc.Iterable reads as Iterable.
        _text = _hint.__name__ if isinstance(_hint, type) else _re.sub(r"\w+\.", "", repr(_hint))
        _lines.append(f"| `{_name}` | `{_text}` |")
    mo.md(
        "What the hints on `total_area` say, read back with `typing.get_type_hints`:\n\n"
        + "\n".join(_lines)
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Reading hints

    | Hint | Means |
    | --- | --- |
    | `list[str]`, `dict[str, float]` | a list of text; a dictionary from text to numbers |
    | `str \| None` | text, or `None` |
    | `Iterable[Parcel]` | anything you can loop over that gives parcels: a list, a generator |
    | `Literal["acres", "square feet"]` | only one of these exact values |
    | `Callable[[float], float]` | a function that takes a number and returns one |
    | `TypedDict` | a dictionary with these exact keys and value types |

    ## Python does not enforce them

    Hints are for tools and people. Pick a value to pass to `area(acres: float)`.
    """)
    return


@app.cell
def _(mo):
    passed = mo.ui.dropdown(
        options={"2.5 (a float)": 2.5, "2 (an int, also fine)": 2, '"2.5" (text)': "2.5"},
        value="2.5 (a float)",
        label="Pass",
    )
    passed
    return (passed,)


@app.cell
def _(mo, passed):
    def area(acres: float) -> float:
        return acres * 43_560

    try:
        _result = area(passed.value)
        if isinstance(_result, str):
            _shown = mo.callout(
                mo.md(
                    f"`area({passed.value!r})` ran without an error, and gave text "
                    f"{len(_result):,} characters long: the text repeated 43,560 times. A "
                    "wrong answer, with nothing to warn you, until a type checker flags it."
                ),
                kind="warn",
            )
        else:
            _shown = mo.md(f"`area({passed.value!r})` gives `{_result!r}`.")
    except TypeError as _error:
        _shown = mo.callout(mo.md(f"`TypeError: {_error}`"), kind="warn")
    _shown
    return (area,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    That last one is why type checkers exist: `"2.5" * 43_560` runs, and makes a string of
    108,900 characters. Run one over a project, without installing anything, with
    `uvx ty check` or `uvx mypy src`.

    ## Try this

    Add hints to every parameter of `describe` below, and its return value:
    `parcel_id` is text, `acres` a float, `zoning` text that defaults to `"unzoned"`, and it
    returns text.
    """)
    return


@app.cell
def _():
    def describe(parcel_id, acres, zoning="unzoned"):
        return f"{parcel_id}: {acres:.2f} acres, {zoning}"

    return (describe,)


@app.cell
def _(describe, get_type_hints, mo):
    _hints = get_type_hints(describe)
    _wanted = {"parcel_id": str, "acres": float, "zoning": str, "return": str}
    if _hints == _wanted:
        _message = mo.callout(
            mo.md("Right: every parameter and the return value are hinted."), kind="success"
        )
    else:
        _missing = sorted(set(_wanted) - set(_hints))
        _message = mo.callout(
            mo.md(f"Still to hint: `{_missing or 'check the types'}`"), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Hint every function's parameters and return value; local variables rarely need it.
    - Prefer the built-in forms: `list[str]`, `dict[str, int]`, `str | None`.
    - Accept broad types (`Iterable`), return precise ones (`list[str]`).
    - A dataclass's fields are type hints too, and so are Typer's command options.
    """)
    return


if __name__ == "__main__":
    app.run()
