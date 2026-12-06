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
    # Functions

    A **function** is a named, reusable piece of code. It takes **parameters**, does one
    job, and **returns** a result. The type hints after the colons and the arrow say what
    goes in and what comes out.
    """)
    return


@app.cell
def _():
    def price_per_square_foot(price: float, square_feet: float) -> float:
        """Return the price divided by the area, rounded to cents."""
        if square_feet <= 0:
            raise ValueError("square_feet must be more than zero")
        return round(price / square_feet, 2)

    return (price_per_square_foot,)


@app.cell
def _(mo):
    price = mo.ui.slider(
        start=50_000, stop=1_000_000, step=5_000, value=325_000, label="Price in dollars"
    )
    area = mo.ui.slider(start=500, stop=5_000, step=50, value=1_850, label="Square feet")
    mo.hstack([price, area], justify="start", gap=2)
    return area, price


@app.cell
def _(area, mo, price, price_per_square_foot):
    _result = price_per_square_foot(price.value, area.value)
    mo.md(
        f"`price_per_square_foot({price.value:,}, {area.value:,})` returns "
        f"**{_result:,.2f}** dollars per square foot."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Defaults and keyword arguments

    A parameter with a default can be left out. Parameters after `*` must be named when
    you call the function, which makes the call easier to read.
    """)
    return


@app.cell
def _(mo):
    def acres_to_square_feet(acres: float, *, rounded: bool = True) -> float:
        """Convert acres to square feet; there are 43,560 square feet in an acre."""
        square_feet = acres * 43_560
        return round(square_feet) if rounded else square_feet

    _calls = [
        ("acres_to_square_feet(1.5)", acres_to_square_feet(1.5)),
        ("acres_to_square_feet(0.123, rounded=False)", acres_to_square_feet(0.123, rounded=False)),
    ]
    _lines = ["| Call | Result |", "| --- | --- |"]
    for _call, _result in _calls:
        _lines.append(f"| `{_call}` | `{_result}` |")
    mo.md("\n".join(_lines))
    return (acres_to_square_feet,)


@app.cell
def _(mo, price_per_square_foot):
    mo.md(
        "The text in triple quotes under `def` is the **docstring**. Editors show it when "
        "you hover over a call, and `help()` prints it:\n\n"
        f"`{price_per_square_foot.__doc__}`"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Finish `square_feet_to_acres` in the next cell: replace `return 0.0` with the real
    calculation. The check below it turns green when 87,120 square feet gives 2 acres.
    """)
    return


@app.cell
def _():
    def square_feet_to_acres(square_feet: float) -> float:
        """Convert square feet to acres; there are 43,560 square feet in an acre."""
        return 0.0

    return (square_feet_to_acres,)


@app.cell
def _(mo, square_feet_to_acres):
    _got = square_feet_to_acres(87_120)
    if abs(_got - 2.0) < 1e-9:
        _message = mo.callout(mo.md("Right: 87,120 square feet is 2 acres."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`square_feet_to_acres(87_120)` returned `{_got}`; it should return `2.0`."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - One job per function, named with a verb: `load_parcels`, `price_per_square_foot`.
    - Type hints and a docstring tell readers, and Claude Code, what it expects.
    - Small functions are easy to test: `assert square_feet_to_acres(87_120) == 2`.
    """)
    return


if __name__ == "__main__":
    app.run()
