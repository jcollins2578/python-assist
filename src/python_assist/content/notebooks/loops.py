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
    # Conditions and loops

    Programs decide with `if`, `elif` and `else`, and repeat work with loops. The
    indentation, four spaces, shows which lines belong to which block.
    """)
    return


@app.cell
def _():
    sizes = [0.4, 1.2, 2.5, 3.75, 6.0, 12.5]
    return (sizes,)


@app.cell
def _(mo):
    threshold = mo.ui.slider(
        start=0.5, stop=13, step=0.5, value=2.5, label="Large means at least (acres)"
    )
    threshold
    return (threshold,)


@app.cell
def _(mo, sizes, threshold):
    def size_class(acres: float) -> str:
        """Name a parcel's size class using the threshold from the slider."""
        if acres >= threshold.value:
            return "large"
        elif acres >= 1:
            return "medium"
        else:
            return "small"

    _lines = ["| # | Acres | Class |", "| --- | --- | --- |"]
    for _number, _acres in enumerate(sizes, start=1):
        _lines.append(f"| {_number} | {_acres} | {size_class(_acres)} |")
    large_count = 0
    for _acres in sizes:
        if size_class(_acres) == "large":
            large_count += 1
    mo.md("\n".join(_lines) + f"\n\n**{large_count}** large parcels.")
    return large_count, size_class


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## while, break and continue

    A `while` loop repeats as long as its condition is true, so make sure something
    changes each time round, or it never stops. `break` leaves a loop early; `continue`
    skips to the next round.
    """)
    return


@app.cell
def _(mo):
    _value = 1.0
    _rounds = 0
    while _value < 1_000 and _rounds < 100:  # the second test is a safety net
        _value *= 2
        _rounds += 1

    _first_big = None
    for _acres in [0.4, 1.2, 6.0, 12.5]:
        if _acres < 1:
            continue
        if _acres > 5:
            _first_big = _acres
            break

    mo.md(
        f"Doubling from 1 passes 1,000 after **{_rounds}** rounds ({_value:,.0f}). "
        f"The first parcel over 5 acres is **{_first_big}**."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Two lists side by side

    `zip` walks through two lists together, pairing their items.
    """)
    return


@app.cell
def _(mo, sizes):
    _ids = ["P-11", "P-12", "P-13", "P-14", "P-15", "P-16"]
    _lines = []
    for _parcel_id, _acres in zip(_ids, sizes):
        _lines.append(f"- {_parcel_id}: {_acres} acres")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Move the slider so exactly two parcels count as large.
    2. Add a size to `sizes`. Why does the `zip` list not show it?
    3. Remove `and _rounds < 100` from the `while` line. Is it still safe? Why?
    """)
    return


@app.cell
def _(large_count, mo):
    if large_count == 2:
        _message = mo.callout(mo.md("Right: exactly two large parcels."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"{large_count} parcels are large. Move the slider for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Use `for` when you know what you are looping over: rows in a file, items in a list.
    - Use `enumerate` instead of keeping your own counter.
    - Keep conditions short. When one grows long, give it a name:
      `is_large = acres >= threshold`.
    """)
    return


if __name__ == "__main__":
    app.run()
