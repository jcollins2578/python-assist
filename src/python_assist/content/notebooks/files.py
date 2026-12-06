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
    # Files and paths

    Programs read and write files. `pathlib.Path` stands for a path: it joins parts with
    `/`, tells you a file's name and extension, and reads and writes text. Everything in
    this notebook happens in a temporary scratch folder.
    """)
    return


@app.cell
def _():
    import csv
    import json
    import tempfile
    from pathlib import Path

    scratch = Path(tempfile.mkdtemp(prefix="pyassist-files-"))
    return Path, csv, json, scratch, tempfile


@app.cell
def _(Path, mo, scratch):
    _example = scratch / "data" / "parcels.csv"
    _parts = [
        ("path.name", _example.name),
        ("path.stem", _example.stem),
        ("path.suffix", _example.suffix),
        ("path.parent.name", _example.parent.name),
        ("path.exists()", _example.exists()),
        ("Path.home()", Path.home()),
    ]
    _lines = [
        '`path = scratch / "data" / "parcels.csv"`',
        "",
        "| Expression | Result |",
        "| --- | --- |",
    ]
    for _expression, _result in _parts:
        _lines.append(f"| `{_expression}` | `{_result!r}` |")
    mo.md("\n".join(_lines))
    return


@app.cell
def _(mo):
    note = mo.ui.text_area(
        value="Parcel P-0012 is vacant.\nParcel P-0013 has a shed.",
        label="Note to save",
        full_width=True,
    )
    note
    return (note,)


@app.cell
def _(mo, note, scratch):
    note_file = scratch / "note.txt"
    note_file.write_text(note.value, encoding="utf-8")
    _written = note_file.read_text(encoding="utf-8")
    with note_file.open("a", encoding="utf-8") as _handle:
        _handle.write("\nAdded with open() in append mode.")
    _line_count = len(note_file.read_text(encoding="utf-8").splitlines())
    mo.md(
        f"Wrote {len(_written)} characters to `{note_file.name}`, then appended a line. "
        f"It now has **{_line_count} lines**."
    )
    return (note_file,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## CSV files

    The `csv` module writes rows and reads them back as dictionaries. Open CSV files with
    `newline=""`, and always say `encoding="utf-8"` on Windows.
    """)
    return


@app.cell
def _(csv, mo, scratch):
    _records = [
        {"id": "P-0012", "acres": 3.75, "zoning": "R-2"},
        {"id": "P-0013", "acres": 0.4, "zoning": "C-1"},
        {"id": "P-0014", "acres": 12.5, "zoning": "I-1"},
    ]
    csv_file = scratch / "parcels.csv"
    with csv_file.open("w", newline="", encoding="utf-8") as _handle:
        _writer = csv.DictWriter(_handle, fieldnames=["id", "acres", "zoning"])
        _writer.writeheader()
        _writer.writerows(_records)
    mo.md(
        "\n".join(
            [
                f"Wrote `{csv_file.name}`:",
                "",
                "```text",
                csv_file.read_text(encoding="utf-8"),
                "```",
            ]
        )
    )
    return (csv_file,)


@app.cell
def _(csv, csv_file, mo):
    with csv_file.open(newline="", encoding="utf-8") as _handle:
        rows = list(csv.DictReader(_handle))
    _first = rows[0]["acres"]
    mo.vstack(
        [
            mo.ui.table(rows, selection=None),
            mo.md(
                f"`rows[0]['acres']` is `{_first!r}`, a `{type(_first).__name__}`: "
                "CSV gives everything back as text."
            ),
        ]
    )
    return (rows,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## JSON files

    JSON keeps structure: lists, dictionaries, numbers, text, `true`, `false` and `null`.
    """)
    return


@app.cell
def _(json, mo, rows, scratch):
    json_file = scratch / "parcels.json"
    json_file.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    _loaded = json.loads(json_file.read_text(encoding="utf-8"))
    mo.md(f"Saved {len(_loaded)} records to `{json_file.name}` and read them back.")
    return (json_file,)


@app.cell
def _(csv_file, json_file, mo, note_file, scratch):
    _names = sorted(path.name for path in scratch.iterdir())
    _expected = {csv_file.name, json_file.name, note_file.name}
    mo.md(
        f"The scratch folder holds `{_names}`. "
        f"`scratch.glob('*.csv')` would find only `{csv_file.name}`. "
        f"All three files written: **{_expected <= set(_names)}**"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Type a longer note and watch the line count change.
    2. CSV gives back text. Change the cell that reads the CSV so `acres` comes back as a
       number. One way: `rows = [{**row, "acres": float(row["acres"])} for row in
       csv.DictReader(_handle)]`.
    """)
    return


@app.cell
def _(mo, rows):
    if isinstance(rows[0]["acres"], float):
        _message = mo.callout(mo.md("Right: `acres` is a number now."), kind="success")
    else:
        _message = mo.callout(
            mo.md("`acres` is still text. Convert it while reading, for task 2."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Build paths with `Path` and `/`; they work on Windows and everywhere else.
    - Use `with` when you open a file, so it is closed even if something fails.
    - Pass `encoding="utf-8"` every time; Windows' default is different.
    - Keep large or private data files out of git: list them in `.gitignore`.
    """)
    return


if __name__ == "__main__":
    app.run()
