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
    # CSV files

    CSV looks simple: values separated by commas, one row per line. Then a value contains a
    comma, or a quote, or Excel saves the file with semicolons. The `csv` module handles all
    of that; splitting lines on commas yourself does not. Edit the text and compare.
    """)
    return


@app.cell
def _(mo):
    text = mo.ui.text_area(
        value=(
            "parcel_id,owner,acres,zoning\n"
            'P-0012,"Smith, Jane",3.75,R-2\n'
            'P-0013,"The ""Oak"" Trust",0.40,R-1\n'
            "P-0014,City of Trenton,12.00,AG\n"
        ),
        label="CSV text",
        full_width=True,
        rows=6,
    )
    delimiter = mo.ui.dropdown(
        options={"comma": ",", "semicolon": ";", "tab": "\t"}, value="comma", label="Delimiter"
    )
    mo.vstack([text, delimiter])
    return delimiter, text


@app.cell
def _(delimiter, mo, text):
    import csv
    import io

    rows = list(csv.DictReader(io.StringIO(text.value), delimiter=delimiter.value))
    _naive = [line.split(delimiter.value) for line in text.value.strip().splitlines()]
    mo.vstack(
        [
            mo.md("**With `csv.DictReader`:** one dictionary per row, keyed by the header."),
            mo.ui.table(rows, selection=None),
            mo.md(
                "**Splitting each line yourself:** count the pieces per line, which should all "
                f"be 4: `{[len(_pieces) for _pieces in _naive]}`"
            ),
        ]
    )
    return csv, io, rows


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    `"Smith, Jane"` is one value: the quotes protect its comma. A quote inside a value is
    written twice, `""Oak""`. Split by hand and those rows fall apart.

    ## Writing CSV

    `csv.DictWriter` adds the quotes where a value needs them. Always open the file with
    `newline=""`, or Windows ends up with blank lines between rows.
    """)
    return


@app.cell
def _(csv, io, mo):
    _out = io.StringIO()
    _writer = csv.DictWriter(_out, fieldnames=["parcel_id", "owner", "acres"])
    _writer.writeheader()
    _writer.writerow({"parcel_id": "P-0015", "owner": 'Lee, "Sam"', "acres": 1.5})
    _writer.writerow({"parcel_id": "P-0016", "owner": "Park Trust", "acres": 2})
    mo.md(f"```text\n{_out.getvalue()}```")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Excel and CSV

    - Excel in many European settings saves with semicolons: choose the delimiter to match.
    - Excel's "CSV UTF-8" adds an invisible byte-order mark at the start. Read such files with
      `encoding="utf-8-sig"`, or the first column name starts with a stray `﻿`.

    ## Try this

    Every value from `DictReader` is text. Complete `total_acres` so it adds up the `acres`
    column as numbers.
    """)
    return


@app.cell
def _():
    def total_acres(rows):
        """The sum of the acres column, as a number."""
        return 0

    return (total_acres,)


@app.cell
def _(mo, rows, total_acres):
    _expected = round(sum(float(_row["acres"]) for _row in rows if _row.get("acres")), 2)
    _got = total_acres(rows)
    if isinstance(_got, (int, float)) and round(_got, 2) == _expected and _expected:
        _message = mo.callout(mo.md(f"Right: {_got:.2f} acres."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`total_acres` gives `{_got!r}`; the column adds up to {_expected}."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Read with `csv.DictReader` and convert each column you need, once, as you read.
    - Open files with `newline=""` and an encoding, `utf-8-sig` for files from Excel.
    - For Excel workbooks themselves, `pyassist add spreadsheets` adds tested code that reads
      and writes `.xlsx` files with openpyxl.
    """)
    return


if __name__ == "__main__":
    app.run()
