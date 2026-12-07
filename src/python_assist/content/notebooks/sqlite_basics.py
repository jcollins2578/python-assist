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
    # SQLite

    SQLite is a whole database in one file, built into Python as `sqlite3`. You talk to it in
    SQL: create a table, insert rows, then ask questions with `SELECT`. This notebook keeps
    its database in memory, so nothing is saved.
    """)
    return


@app.cell
def _():
    import sqlite3

    database = sqlite3.connect(":memory:")
    database.row_factory = sqlite3.Row
    database.execute(
        "CREATE TABLE parcel (parcel_id TEXT PRIMARY KEY, owner TEXT, acres REAL, zoning TEXT)"
    )
    database.executemany(
        "INSERT INTO parcel VALUES (?, ?, ?, ?)",
        [
            ("P-0012", "Jane Smith", 3.75, "R-2"),
            ("P-0013", "Oak Trust", 0.40, "R-1"),
            ("P-0014", "City of Trenton", 12.00, "AG"),
            ("P-0015", "Sam Lee", 1.50, "R-1"),
            ("P-0016", "Park Trust", 2.25, "R-2"),
            ("P-0017", "Ana Ruiz", 0.85, "C-1"),
        ],
    )
    database.commit()
    return database, sqlite3


@app.cell
def _(mo):
    query = mo.ui.text_area(
        value=(
            "SELECT zoning, COUNT(*) AS parcels, SUM(acres) AS acres\n"
            "FROM parcel\nGROUP BY zoning\nORDER BY acres DESC"
        ),
        label="SQL",
        full_width=True,
        rows=4,
    )
    query
    return (query,)


@app.cell
def _(database, mo, query, sqlite3):
    def run(sql: str) -> list[dict]:
        """Run a query and return its rows as dictionaries."""
        return [dict(_row) for _row in database.execute(sql).fetchall()]

    try:
        _shown = mo.ui.table(run(query.value), selection=None)
    except sqlite3.Error as _error:
        _shown = mo.callout(mo.md(f"SQLite says: `{_error}`"), kind="warn")
    _shown
    return (run,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The parts of a query

    - `SELECT columns FROM table` picks what to show; `*` means every column.
    - `WHERE acres > 2` keeps only the rows that match.
    - `GROUP BY zoning` makes one row per zoning, and `COUNT(*)`, `SUM(acres)` or
      `AVG(acres)` summarize each group.
    - `ORDER BY acres DESC` sorts, largest first.

    ## Values go in as parameters

    Never paste a value into SQL text yourself. Pass it separately, with a `?` in the SQL.
    Type a name with a quote in it below, such as `O'Brien`, and compare the two ways.
    """)
    return


@app.cell
def _(mo):
    owner = mo.ui.text(value="O'Brien", label="Owner to look up")
    owner
    return (owner,)


@app.cell
def _(database, mo, owner, sqlite3):
    _pasted = f"SELECT * FROM parcel WHERE owner = '{owner.value}'"
    try:
        database.execute(_pasted).fetchall()
        _pasted_result = "ran"
    except sqlite3.Error as _error:
        _pasted_result = f"failed: `{_error}`"
    _found = database.execute("SELECT * FROM parcel WHERE owner = ?", (owner.value,)).fetchall()
    mo.md(
        f"Pasted into the SQL, `{_pasted}` {_pasted_result}.\n\n"
        f"As a parameter, `WHERE owner = ?` ran safely and found {len(_found)} parcels. "
        "A quote in the data can never change the SQL that way."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Change `big_parcels` below so it lists the id and acres of every parcel over 2 acres,
    largest first.
    """)
    return


@app.cell
def _():
    big_parcels = "SELECT parcel_id, acres FROM parcel"
    return (big_parcels,)


@app.cell
def _(big_parcels, mo, run, sqlite3):
    try:
        _rows = run(big_parcels)
        _ok = [(_r.get("parcel_id"), _r.get("acres")) for _r in _rows] == [
            ("P-0014", 12.0),
            ("P-0012", 3.75),
            ("P-0016", 2.25),
        ]
    except sqlite3.Error:
        _ok = False
    if _ok:
        _message = mo.callout(mo.md("Right: three parcels, largest first."), kind="success")
    else:
        _message = mo.callout(
            mo.md("Not yet: add a `WHERE` and an `ORDER BY` to `big_parcels`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Use `with connection:` around changes: it commits them together, or rolls them all back
      if something fails.
    - Keep the SQL in one module, so the rest of the program never writes SQL itself.
    - `pyassist add sqlite` adds a tested `Store` class to start from.
    """)
    return


if __name__ == "__main__":
    app.run()
