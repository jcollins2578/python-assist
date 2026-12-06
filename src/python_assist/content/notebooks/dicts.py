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
    # Dictionaries

    A **dictionary** (`dict`) maps **keys** to **values**, like a lookup table. Keys are
    usually strings; values can be anything, including other dictionaries and lists.
    """)
    return


@app.cell
def _():
    parcel = {"id": "P-0012", "acres": 3.75, "zoning": "R-2", "owner": "City of Example"}
    return (parcel,)


@app.cell
def _(mo, parcel):
    field = mo.ui.dropdown(
        options=list(parcel),
        value="zoning" if "zoning" in parcel else None,
        label="Look up",
    )
    field
    return (field,)


@app.cell
def _(field, mo, parcel):
    _key = field.value
    _examples = [
        (f'parcel["{_key}"]', parcel[_key] if _key in parcel else None),
        ('parcel.get("flood_zone")', parcel.get("flood_zone")),
        ('parcel.get("flood_zone", "unknown")', parcel.get("flood_zone", "unknown")),
        ("list(parcel.keys())", list(parcel.keys())),
        ("len(parcel)", len(parcel)),
        ('"owner" in parcel', "owner" in parcel),
    ]
    _lines = ["| Expression | Result |", "| --- | --- |"]
    for _expression, _result in _examples:
        _lines.append(f"| `{_expression}` | `{_result!r}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Counting with a dictionary

    A dictionary is the natural way to count: the thing is the key, the count is the
    value. `collections.Counter` does the same in one line.
    """)
    return


@app.cell
def _(mo):
    import collections as _collections

    _zones = ["R-2", "C-1", "R-2", "I-1", "R-2", "C-1"]
    _counts = {}
    for _zone in _zones:
        _counts[_zone] = _counts.get(_zone, 0) + 1
    mo.md(f"By hand: `{_counts}`\n\nWith `Counter`: `{dict(_collections.Counter(_zones))}`")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Records

    A list of dictionaries is a simple table: one dictionary per row, with the same keys
    in each.
    """)
    return


@app.cell
def _():
    records = [
        {"id": "P-0012", "acres": 3.75, "zoning": "R-2"},
        {"id": "P-0013", "acres": 0.40, "zoning": "C-1"},
        {"id": "P-0014", "acres": 12.5, "zoning": "I-1"},
        {"id": "P-0015", "acres": 1.20, "zoning": "R-2"},
    ]
    return (records,)


@app.cell
def _(mo, records):
    _total = sum(row["acres"] for row in records)
    _residential = [row["id"] for row in records if row["zoning"].startswith("R")]
    mo.vstack(
        [
            mo.ui.table(records, selection=None),
            mo.md(f"Total: **{_total:.2f} acres**. Residential: `{_residential}`"),
        ]
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Add `"flood_zone": "X"` to `parcel`. What does `parcel.get("flood_zone", "unknown")`
       show now?
    2. Pick each field in the drop-down. Which value is not a string?
    3. Add a fifth record with zoning `"R-1"`. Does it count as residential?
    """)
    return


@app.cell
def _(mo, parcel):
    if "flood_zone" in parcel:
        _message = mo.callout(
            mo.md(f'Right: `parcel["flood_zone"]` is `{parcel["flood_zone"]!r}`.'), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md("No `flood_zone` key yet. Add one to `parcel` for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - JSON files and most web APIs hand you dictionaries.
    - `.get(key, default)` avoids a `KeyError` when a key may be missing.
    - `{row["id"]: row for row in records}` indexes records by id for fast lookup.
    """)
    return


if __name__ == "__main__":
    app.run()
