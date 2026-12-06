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
    # Lists

    A **list** holds values in order. Positions start at **0**, and negative positions
    count back from the end. A slice such as `streets[1:3]` takes positions 1 and 2:
    the start is included and the stop is not.
    """)
    return


@app.cell
def _():
    streets = ["Main", "Oak", "Pine", "Elm", "Cedar", "Maple"]
    return (streets,)


@app.cell
def _(mo, streets):
    _examples = [
        ("streets[0]", streets[0] if streets else "the list is empty"),
        ("streets[-1]", streets[-1] if streets else "the list is empty"),
        ("streets[1:3]", streets[1:3]),
        ("streets[::2]", streets[::2]),
        ("len(streets)", len(streets)),
        ('"Oak" in streets', "Oak" in streets),
        ("sorted(streets)", sorted(streets)),
        ("sorted(streets, reverse=True)", sorted(streets, reverse=True)),
    ]
    _lines = ["| Expression | Result |", "| --- | --- |"]
    for _expression, _result in _examples:
        _lines.append(f"| `{_expression}` | `{_result!r}` |")
    mo.md("\n".join(_lines))
    return


@app.cell
def _(mo):
    how_many = mo.ui.slider(start=0, stop=10, value=3, label="How many from the start")
    how_many
    return (how_many,)


@app.cell
def _(how_many, mo, streets):
    mo.md(f"`streets[:{how_many.value}]` is `{streets[: how_many.value]}`")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Changing a list

    In a normal script you change lists in place: `append` adds to the end, `insert` adds
    at a position, `remove` deletes a value, `pop` takes the last item off, and `sort`
    reorders.

    In a marimo notebook, change only a list that the same cell created, or build a new
    list (`streets + ["Birch"]`, `sorted(streets)`). marimo re-runs cells when a name is
    *assigned*, not when a list is changed in place somewhere else. The cell below works
    on its own copy.
    """)
    return


@app.cell
def _(mo):
    new_street = mo.ui.text(value="Birch", label="Add a street")
    new_street
    return (new_street,)


@app.cell
def _(mo, new_street, streets):
    _working = list(streets)
    _working.append(new_street.value)
    _working.insert(0, "Ash")
    _last = _working.pop()
    _working.sort()
    mo.md(
        "\n".join(
            [
                f"- `append` then `insert`, and `pop()` took back **{_last!r}**.",
                f"- After `sort()`: `{_working}`",
                f"- The original `streets` is unchanged: `{streets}`",
            ]
        )
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Add two streets to the `streets` list in its cell, so it holds 8.
    2. Move the slider past the end of the list. Why is there no error?
    3. Type a street that is already in the list. Does `append` mind?
    """)
    return


@app.cell
def _(mo, streets):
    if len(streets) == 8:
        _message = mo.callout(
            mo.md("Right: 8 streets. A slice past the end just stops at the end."),
            kind="success",
        )
    else:
        _message = mo.callout(
            mo.md(f"The list holds {len(streets)} streets. Add two in its cell for task 1."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Lists keep order and allow duplicates. Use a set when values must be unique.
    - `sorted(items)` returns a new list; `items.sort()` changes the list and returns
      `None`. So `result = items.sort()` leaves `result` empty-handed, a classic surprise.
    - Walk through a list with `for street in streets:` (see the loops notebook).
    """)
    return


if __name__ == "__main__":
    app.run()
