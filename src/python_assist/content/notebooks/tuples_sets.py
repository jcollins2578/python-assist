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
    # Tuples and sets

    A **tuple** is like a list that cannot change: right for a fixed group of values such
    as a coordinate pair. A **set** holds unique values in no particular order: right for
    "is this in there?" and for comparing two groups.
    """)
    return


@app.cell
def _(mo):
    point = (512.5, 1048.0)
    x, y = point
    hundreds, remainder = divmod(1048, 100)
    try:
        point[0] = 0
        _attempt = "it changed (unexpected)"
    except TypeError as _error:
        _attempt = f"TypeError: {_error}"
    mo.md(
        "\n".join(
            [
                f"- `point = {point}`, unpacked into `x = {x}` and `y = {y}`",
                f"- `divmod(1048, 100)` returns a tuple: `({hundreds}, {remainder})`",
                f"- `point[0] = 0` fails with `{_attempt}`",
            ]
        )
    )
    return hundreds, point, remainder, x, y


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Comparing groups with sets

    Pick the zones each city allows. Set operations answer the comparison questions:
    `|` either city, `&` both cities, `-` only the first, `^` exactly one of them.
    """)
    return


@app.cell
def _():
    all_zones = ["R-1", "R-2", "R-3", "C-1", "C-2", "I-1", "MU"]
    return (all_zones,)


@app.cell
def _(all_zones, mo):
    city_a = mo.ui.multiselect(options=all_zones, value=["R-1", "R-2", "C-1"], label="City A")
    city_b = mo.ui.multiselect(options=all_zones, value=["R-2", "C-1", "I-1"], label="City B")
    mo.hstack([city_a, city_b], justify="start", gap=2)
    return city_a, city_b


@app.cell
def _(city_a, city_b, mo):
    a = set(city_a.value)
    b = set(city_b.value)
    mo.md(
        "\n".join(
            [
                f"- `a | b`, union, allowed in either city: `{sorted(a | b)}`",
                f"- `a & b`, intersection, allowed in both: `{sorted(a & b)}`",
                f"- `a - b`, difference, only city A: `{sorted(a - b)}`",
                f"- `a ^ b`, symmetric difference, exactly one city: `{sorted(a ^ b)}`",
            ]
        )
    )
    return a, b


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Removing duplicates

    `set()` drops duplicates but forgets the order. `dict.fromkeys()` drops them and
    keeps the order.
    """)
    return


@app.cell
def _(mo):
    _visits = ["Oak", "Main", "Oak", "Pine", "Main"]
    mo.md(
        "\n".join(
            [
                f"- `sorted(set(visits))`: `{sorted(set(_visits))}`",
                f"- `list(dict.fromkeys(visits))`: `{list(dict.fromkeys(_visits))}`",
            ]
        )
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Choose zones so the two cities share exactly one.
    2. Make city B allow everything city A allows, plus one more. What is `a - b` now?
    3. Change `point` to three numbers. What happens to `x, y = point`, and why?
    """)
    return


@app.cell
def _(a, b, mo):
    if len(a & b) == 1:
        _message = mo.callout(
            mo.md(f"Right: the cities share exactly `{sorted(a & b)}`."), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md(f"They share {len(a & b)} zones now. Adjust the lists for task 1."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Return two results from a function as a tuple: `return total, count`, then
      `total, count = summarize(rows)`.
    - Compare two lists of ids with sets: `set(ids_in_file_a) - set(ids_in_file_b)` finds
      the ones missing from file B.
    - Checking `value in a_set` stays fast however big the set grows.
    """)
    return


if __name__ == "__main__":
    app.run()
