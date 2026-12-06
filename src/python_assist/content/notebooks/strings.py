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
    # Strings and f-strings

    A **string** (`str`) is text. Strings never change: every string method returns a
    *new* string and leaves the original alone. Type in the box and watch the methods work.
    """)
    return


@app.cell
def _(mo):
    raw = mo.ui.text(value="  main street PARCEL 12  ", label="Messy text", full_width=True)
    raw
    return (raw,)


@app.cell
def _(mo, raw):
    _text = raw.value
    _examples = [
        ("text.strip()", _text.strip()),
        ("text.lower()", _text.lower()),
        ("text.upper()", _text.upper()),
        ("text.strip().title()", _text.strip().title()),
        ('text.replace("PARCEL", "Parcel")', _text.replace("PARCEL", "Parcel")),
        ("text.split()", _text.split()),
        ("len(text)", len(_text)),
        ('"street" in text', "street" in _text),
    ]
    _lines = ["| Expression | Result |", "| --- | --- |"]
    for _expression, _result in _examples:
        _lines.append(f"| `{_expression}` | `{_result!r}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## f-strings

    Put `f` before the quotes and Python fills in whatever is inside `{}`. After a colon
    you can say how to format it: `:04d` pads a whole number with zeros, `:,.2f` adds
    thousands separators and two decimals, and `:.1%` shows a percentage.
    """)
    return


@app.cell
def _(mo):
    parcel_number = mo.ui.slider(start=1, stop=500, value=12, label="Parcel number")
    assessed = mo.ui.number(
        start=0, stop=10_000_000, step=0.01, value=245_000.5, label="Assessed value"
    )
    mo.hstack([parcel_number, assessed], justify="start", gap=2)
    return assessed, parcel_number


@app.cell
def _(assessed, mo, parcel_number):
    label = f"Parcel {parcel_number.value:04d}"
    _share = assessed.value / 1_000_000
    _examples = [
        ('f"Parcel {number:04d}"', label),
        ('f"USD {value:,.2f}"', f"USD {assessed.value:,.2f}"),
        ('f"{share:.1%} of a million"', f"{_share:.1%} of a million"),
        ('f"{label!r}"', f"{label!r}"),
        ('f"[{label:>14}]"', f"[{label:>14}]"),
    ]
    _lines = ["| f-string | Result |", "| --- | --- |"]
    for _code, _result in _examples:
        _lines.append(f"| `{_code}` | `{_result}` |")
    mo.md("\n".join(_lines))
    return (label,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Type your own messy text in the box. Which method would clean it best?
    2. Move the slider to parcel 7, so the label reads `Parcel 0007`.
    3. Then change `:04d` to `:06d` in the cell above and watch the label change.
    """)
    return


@app.cell
def _(label, mo):
    if label == "Parcel 0007":
        _message = mo.callout(mo.md("Right: `:04d` pads 7 to four digits."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"The label is `{label}`. Move the slider to 7 for task 2."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Clean text the moment you read it: `.strip()` the spaces and pick one case.
    - Build messages and file names with f-strings: `f"report-{year}.csv"`.
    - `text.upper()` gives you a new string. Assign it if you want to keep it:
      `text = text.upper()`.
    """)
    return


if __name__ == "__main__":
    app.run()
