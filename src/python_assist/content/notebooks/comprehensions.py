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
    # Comprehensions

    A **comprehension** builds a list, dict or set from another collection in one line:

    `[expression for item in items if condition]`

    Read it as "the expression, for each item, keeping only the items where the condition
    holds".
    """)
    return


@app.cell
def _():
    values = list(range(1, 21))
    return (values,)


@app.cell
def _(mo, values):
    _squares_loop = []
    for _value in values:
        _squares_loop.append(_value * _value)
    _squares_comprehension = [v * v for v in values]
    mo.md(
        "\n".join(
            [
                f"- With a loop: `{_squares_loop[:6]}` and so on",
                f"- With `[v * v for v in values]`: `{_squares_comprehension[:6]}` and so on",
                f"- The same result: **{_squares_loop == _squares_comprehension}**",
            ]
        )
    )
    return


@app.cell
def _(mo):
    minimum = mo.ui.slider(start=1, stop=20, value=10, label="Keep values of at least")
    minimum
    return (minimum,)


@app.cell
def _(minimum, mo, values):
    kept = [v for v in values if v >= minimum.value]
    mo.md(f"`[v for v in values if v >= {minimum.value}]` gives `{kept}`")
    return (kept,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Dicts, sets and sums

    Curly braces build a dict or a set the same way, and a comprehension without
    brackets inside a function call, such as `sum(...)`, adds up as it goes.
    """)
    return


@app.cell
def _(mo, values):
    _squares_by_value = {v: v * v for v in values if v <= 5}
    _remainders = {v % 3 for v in values}
    _even_total = sum(v for v in values if v % 2 == 0)
    mo.md(
        "\n".join(
            [
                f"- `{{v: v * v for v in values if v <= 5}}` gives `{_squares_by_value}`",
                f"- `{{v % 3 for v in values}}` gives `{_remainders}`",
                f"- `sum(v for v in values if v % 2 == 0)` gives `{_even_total}`",
            ]
        )
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Replace the empty list in the next cell with a comprehension: the squares of the even
    numbers from 1 to 10. The check below it turns green when you have it.
    """)
    return


@app.cell
def _():
    evens_squared = []
    return (evens_squared,)


@app.cell
def _(evens_squared, mo):
    _want = [4, 16, 36, 64, 100]
    if evens_squared == _want:
        _message = mo.callout(
            mo.md("Right: `[n * n for n in range(1, 11) if n % 2 == 0]`."), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md(f"`evens_squared` is `{evens_squared}`; the goal is `{_want}`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Transform and filter rows: `[row for row in rows if row["acres"] > 1]`.
    - Index records by id: `{row["id"]: row for row in rows}`.
    - Use a plain loop when the comprehension needs several conditions, nested loops, or
      does something rather than build something, such as printing or writing files.
    """)
    return


if __name__ == "__main__":
    app.run()
