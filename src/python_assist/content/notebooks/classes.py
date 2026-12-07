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
    # Classes and objects

    A **class** is a new kind of value that you design: it says what data each object
    holds and what it can do. `Parcel` below holds an id, acres and a zoning, and can work
    out its area in square feet. `Portfolio` holds parcels: an object made of other objects.
    """)
    return


@app.cell
def _():
    SQUARE_FEET_PER_ACRE = 43_560

    class Parcel:
        """One parcel of land."""

        def __init__(self, parcel_id: str, acres: float, zoning: str = "unzoned") -> None:
            self.parcel_id = parcel_id
            self.acres = acres
            self.zoning = zoning

        def square_feet(self) -> float:
            """The area in square feet."""
            return self.acres * SQUARE_FEET_PER_ACRE

        def __repr__(self) -> str:
            return f"Parcel({self.parcel_id!r}, {self.acres}, {self.zoning!r})"

    class Portfolio:
        """A named group of parcels."""

        def __init__(self, name: str) -> None:
            self.name = name
            self.parcels: list[Parcel] = []

        def add(self, parcel: Parcel) -> None:
            self.parcels.append(parcel)

        def total_acres(self) -> float:
            return sum(parcel.acres for parcel in self.parcels)

        def __len__(self) -> int:
            return len(self.parcels)

    return Parcel, Portfolio, SQUARE_FEET_PER_ACRE


@app.cell
def _(Parcel):
    sample = [
        Parcel("P-0012", 3.75, "R-2"),
        Parcel("P-0013", 0.4, "R-1"),
        Parcel("P-0014", 1.5, "R-1"),
        Parcel("P-0015", 12.0, "AG"),
        Parcel("P-0016", 2.25, "R-2"),
        Parcel("P-0017", 0.85),
    ]
    return (sample,)


@app.cell
def _(mo, sample):
    how_many = mo.ui.slider(1, len(sample), value=3, label="Parcels to add to the portfolio")
    how_many
    return (how_many,)


@app.cell
def _(Portfolio, how_many, mo, sample):
    portfolio = Portfolio("North side")
    for _parcel in sample[: how_many.value]:
        portfolio.add(_parcel)
    _rows = [
        {
            "parcel_id": _parcel.parcel_id,
            "acres": _parcel.acres,
            "zoning": _parcel.zoning,
            "square_feet()": f"{_parcel.square_feet():,.0f}",
        }
        for _parcel in portfolio.parcels
    ]
    mo.vstack(
        [
            mo.ui.table(_rows, selection=None),
            mo.md(
                f"`len(portfolio)` is **{len(portfolio)}**, and "
                f"`portfolio.total_acres()` is **{portfolio.total_acres():.2f}**."
            ),
        ]
    )
    return (portfolio,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Methods and self

    `parcel.square_feet()` is a shorter way to write `Parcel.square_feet(parcel)`: Python
    passes the object in as `self`. Inside a method, `self.acres` means *this* parcel's
    acres. `__init__` is the method that runs when you create an object, and `__len__` is
    what `len(portfolio)` calls.

    ## A trap: data shared by every object

    A value assigned in the class body, outside any method, belongs to the class, so every
    object shares it. Here both reports end up with both notes.
    """)
    return


@app.cell
def _(mo):
    class SharedNotes:
        notes = []  # in the class body: one list for every object

        def add(self, text: str) -> None:
            self.notes.append(text)

    _first = SharedNotes()
    _second = SharedNotes()
    _first.add("Flood zone")
    _second.add("Easement on the east side")
    mo.md(
        f"`first.notes` is `{_first.notes}` and `second.notes` is `{_second.notes}`: "
        "the same list. Create the list in `__init__` instead: `self.notes = []`."
    )
    return (SharedNotes,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Add a method `largest(self)` to `Portfolio` that returns the parcel with the most
       acres. One way: `max(self.parcels, key=lambda parcel: parcel.acres)`.
    2. Move the slider and check that `largest()` changes with it.
    """)
    return


@app.cell
def _(mo, portfolio):
    if hasattr(portfolio, "largest"):
        _biggest = portfolio.largest()
        _message = mo.callout(
            mo.md(f"Right: the largest parcel is `{_biggest!r}`."), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md("`Portfolio` has no `largest()` method yet. Add one for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Reach for a class when some data and the functions that use it always travel
      together. Plain functions and dictionaries are fine until then.
    - Give objects a `__repr__`, so printing one, or seeing it in a test failure, tells
      you what it holds.
    - When a class is mostly data, a dataclass writes `__init__` and `__repr__` for you:
      `pyassist explore dataclasses`.
    """)
    return


if __name__ == "__main__":
    app.run()
