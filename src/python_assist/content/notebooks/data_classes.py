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
    # Dataclasses

    Many classes are mostly data: a parcel, a reading, a row from a file. For those,
    `@dataclass` reads the list of fields and writes `__init__`, `__repr__` and `__eq__`
    for you. Compare the two versions below: they behave the same.
    """)
    return


@app.cell
def _():
    from dataclasses import FrozenInstanceError, dataclass, field

    class ParcelByHand:
        def __init__(self, parcel_id: str, acres: float, zoning: str = "unzoned") -> None:
            self.parcel_id = parcel_id
            self.acres = acres
            self.zoning = zoning

        def __repr__(self) -> str:
            return f"ParcelByHand(parcel_id={self.parcel_id!r}, acres={self.acres!r}, zoning={self.zoning!r})"

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, ParcelByHand):
                return NotImplemented
            return (self.parcel_id, self.acres, self.zoning) == (
                other.parcel_id,
                other.acres,
                other.zoning,
            )

    @dataclass
    class Parcel:
        parcel_id: str
        acres: float
        zoning: str = "unzoned"

    return FrozenInstanceError, Parcel, ParcelByHand, dataclass, field


@app.cell
def _(Parcel, ParcelByHand, mo):
    _rows = [
        ("repr", repr(ParcelByHand("P-1", 2.0)), repr(Parcel("P-1", 2.0))),
        (
            "same values are equal",
            ParcelByHand("P-1", 2.0) == ParcelByHand("P-1", 2.0),
            Parcel("P-1", 2.0) == Parcel("P-1", 2.0),
        ),
        ("lines of code", "17", "4"),
    ]
    _lines = ["| | By hand | `@dataclass` |", "| --- | --- | --- |"]
    for _label, _by_hand, _generated in _rows:
        _lines.append(f"| {_label} | `{_by_hand}` | `{_generated}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Defaults, and the list trap

    A field with a default must come after the fields without one. A list or dictionary
    default needs `field(default_factory=list)`: it makes a new, empty list for each object.
    (`@dataclass` refuses a plain `= []` outright, because one list would be shared.)
    """)
    return


@app.cell
def _(Parcel, dataclass, field, mo):
    @dataclass
    class Portfolio:
        name: str
        parcels: list[Parcel] = field(default_factory=list)

    _north = Portfolio("North")
    _south = Portfolio("South")
    _north.parcels.append(Parcel("P-1", 1.5))
    mo.md(f"`north` is `{_north}`\n\n`south` is `{_south}`: its own, empty list.")
    return (Portfolio,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Checking values with `__post_init__`

    The generated `__init__` accepts anything. A method called `__post_init__` runs right
    after it, so it is the place to refuse values that make no sense. Move the slider below
    zero.
    """)
    return


@app.cell
def _(mo):
    acres = mo.ui.slider(-2.0, 5.0, step=0.25, value=1.5, label="acres")
    acres
    return (acres,)


@app.cell
def _(acres, dataclass, mo):
    @dataclass
    class CheckedParcel:
        parcel_id: str
        acres: float

        def __post_init__(self) -> None:
            if self.acres < 0:
                raise ValueError(f"acres cannot be negative: {self.acres}")

    try:
        _made = CheckedParcel("P-1", acres.value)
        _message = mo.callout(mo.md(f"Made `{_made}`."), kind="success")
    except ValueError as _error:
        _message = mo.callout(mo.md(f"Refused: `ValueError: {_error}`"), kind="warn")
    _message
    return (CheckedParcel,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Objects that never change

    `@dataclass(frozen=True)` makes objects you cannot change after they are made. That is
    safer for values such as coordinates, and lets them be dictionary keys or set members.
    """)
    return


@app.cell
def _(FrozenInstanceError, dataclass, mo):
    @dataclass(frozen=True)
    class Point:
        x: float
        y: float

    _corner = Point(1.0, 2.0)
    try:
        _corner.x = 5.0
        _result = "changed"
    except FrozenInstanceError as _error:
        _result = f"refused: `FrozenInstanceError: {_error}`"
    mo.md(
        f"Setting `corner.x = 5.0` was {_result}. `{{Point(0, 0), Point(0, 0)}}` holds "
        f"{len({Point(0, 0), Point(0, 0)})} point."
    )
    return (Point,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Give `Parcel` (the dataclass near the top) a method `square_feet(self)` that returns
       `self.acres * 43_560`.
    2. Make a parcel with negative acres in your head: which of the classes above would
       refuse it, and why does only one of them?
    """)
    return


@app.cell
def _(Parcel, mo):
    if hasattr(Parcel, "square_feet") and Parcel("P-1", 2.0).square_feet() == 87_120:
        _message = mo.callout(
            mo.md("Right: `Parcel('P-1', 2.0).square_feet()` is 87,120."), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md("`Parcel` has no working `square_feet()` yet. Add it for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Use a dataclass for records: rows from a file, settings, results.
    - Validate in `__post_init__`, so a bad object can never exist.
    - Reach for `frozen=True` when a value should not change after it is made.
    - Type hints on the fields are required by `@dataclass`, and they document the record.
    """)
    return


if __name__ == "__main__":
    app.run()
