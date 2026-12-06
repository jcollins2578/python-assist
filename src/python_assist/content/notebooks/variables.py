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
    # Variables and types

    A **variable** is a name that points at a value. Python works out each value's
    **type** for you: whole numbers are `int`, numbers with a decimal point are `float`,
    text is `str`, `True` and `False` are `bool`, and `None` means "no value yet".

    This is a live notebook. Change a value in any cell and every cell that uses it
    runs again.
    """)
    return


@app.cell
def _():
    parcels = 12
    area_acres = 3.75
    owner = "City of Example"
    is_vacant = True
    notes = None
    return area_acres, is_vacant, notes, owner, parcels


@app.cell
def _(area_acres, is_vacant, mo, notes, owner, parcels):
    _values = {
        "parcels": parcels,
        "area_acres": area_acres,
        "owner": owner,
        "is_vacant": is_vacant,
        "notes": notes,
    }
    _lines = ["| Name | Value | Type |", "| --- | --- | --- |"]
    for _name, _value in _values.items():
        _lines.append(f"| `{_name}` | `{_value!r}` | `{type(_value).__name__}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Converting between types

    Data often arrives as text, from a file or a form. Convert it as soon as it comes in.
    Two surprises below: `int()` cuts off the decimals instead of rounding, and `bool()`
    is `False` only for empty values, so `bool("no")` is `True`.
    """)
    return


@app.cell
def _(mo):
    _examples = [
        ('int("42")', int("42")),
        ('float("42")', float("42")),
        ("str(42 + 1)", str(42 + 1)),
        ('int(float("3.9"))', int(float("3.9"))),
        ("round(3.9)", round(3.9)),
        ('bool("")', bool("")),
        ('bool("no")', bool("no")),
    ]
    _lines = ["| Expression | Result | Type |", "| --- | --- | --- |"]
    for _expression, _result in _examples:
        _lines.append(f"| `{_expression}` | `{_result!r}` | `{type(_result).__name__}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Numbers that move

    An acre is 43,560 square feet. Move the slider: the next cell multiplies, and the
    result is a `float` because the acres are.
    """)
    return


@app.cell
def _(mo):
    acres = mo.ui.slider(start=0.25, stop=20, step=0.25, value=3.75, label="Acres")
    acres
    return (acres,)


@app.cell
def _(acres, mo):
    square_feet = acres.value * 43_560
    mo.md(
        f"{acres.value} acres is **{square_feet:,.0f} square feet**, "
        f"a `{type(square_feet).__name__}`."
    )
    return (square_feet,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Set the slider to 2 acres, then check the square feet by hand.
    2. In the cell that sets `parcels`, write `owner = 42`. What type does the table show?
    3. Change `is_vacant = True` to `is_vacant = "True"`, with quotes. It looks the same.
       What changed?
    """)
    return


@app.cell
def _(mo, square_feet):
    if square_feet == 2 * 43_560:
        _message = mo.callout(mo.md("Right: 2 acres is 87,120 square feet."), kind="success")
    else:
        _message = mo.callout(
            mo.md(
                f"The slider gives {square_feet:,.0f} square feet. Set it to 2 acres for task 1."
            ),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Name values for what they mean, units included: `area_acres`, not `a`.
    - Convert text to numbers right where it enters your program, for example
      `float(row["acres"])` after reading a CSV file.
    - Use `None` for "not known yet", and test for it with `is None`.
    """)
    return


if __name__ == "__main__":
    app.run()
