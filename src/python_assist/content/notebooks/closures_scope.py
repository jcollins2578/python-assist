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
    # Closures and scope

    When Python meets a name, it looks for it in a fixed order: the function it is in, then
    any function around that one, then the module, then the built-ins. A function made
    inside another one keeps the names it uses from the outer function, even after that
    function has returned. That pairing of a function and its remembered names is a
    **closure**, and it is how decorators and many callbacks work.
    """)
    return


@app.cell
def _():
    def make_converter(factor: float, unit: str):
        """Return a function that converts acres with a fixed factor."""

        def convert(acres: float) -> str:
            return f"{acres * factor:,.2f} {unit}"

        return convert

    to_hectares = make_converter(0.404686, "hectares")
    to_square_feet = make_converter(43_560, "square feet")
    return make_converter, to_hectares, to_square_feet


@app.cell
def _(mo):
    acres = mo.ui.slider(0.5, 20, step=0.5, value=2.5, label="acres")
    acres
    return (acres,)


@app.cell
def _(acres, mo, to_hectares, to_square_feet):
    mo.md(
        f"`to_hectares({acres.value})` gives **{to_hectares(acres.value)}**, and "
        f"`to_square_feet({acres.value})` gives **{to_square_feet(acres.value)}**. Each "
        "function remembers its own factor and unit: "
        f"`to_hectares.__closure__` holds `{[c.cell_contents for c in to_hectares.__closure__]}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Changing a remembered name: nonlocal

    A closure can read the outer names freely. To *assign* to one, declare it `nonlocal`;
    without that, Python makes a new local name instead.
    """)
    return


@app.cell
def _(mo):
    def make_counter():
        count = 0

        def next_number() -> int:
            nonlocal count
            count += 1
            return count

        return next_number

    _ticket = make_counter()
    _other = make_counter()
    _numbers = [_ticket(), _ticket(), _ticket()]
    mo.md(f"One counter gave `{_numbers}`; a second, separate one starts again at `{_other()}`.")
    return (make_counter,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A trap: closures made in a loop

    Functions made in a loop all look the loop variable up when they run, not when they were
    made, so they all see its last value. Passing it as a default argument freezes the value
    at that moment.
    """)
    return


@app.cell
def _(mo):
    # ruff warns about exactly this (B023): here it is the trap being shown.
    _late = [lambda: zoning for zoning in ["R-1", "R-2", "AG"]]  # noqa: B023
    _frozen = [lambda zoning=zoning: zoning for zoning in ["R-1", "R-2", "AG"]]
    mo.md(
        f"Looked up late: `{[_f() for _f in _late]}`. Frozen with a default: "
        f"`{[_f() for _f in _frozen]}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Finish `make_limit` below: it returns a function that says whether a parcel's acres are
    within a limit, so `make_limit(5)(3.2)` is `True` and `make_limit(5)(7)` is `False`.
    """)
    return


@app.cell
def _():
    def make_limit(most: float):
        """Return a function that checks acres against the limit `most`."""

        def within(acres: float) -> bool:
            return False

        return within

    return (make_limit,)


@app.cell
def _(make_limit, mo):
    _small = make_limit(5)
    _large = make_limit(50)
    if _small(3.2) and not _small(7) and _large(7):
        _message = mo.callout(mo.md("Right: each limit is remembered on its own."), kind="success")
    else:
        _message = mo.callout(
            mo.md("Not yet: `within` should compare `acres` with `most`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Use a closure to make several similar functions from one recipe, such as converters.
    - Prefer a small class when the remembered state grows or changes a lot: it is easier to
      read and to test.
    - Decorators are closures: the wrapper remembers the function it wraps.
    """)
    return


if __name__ == "__main__":
    app.run()
