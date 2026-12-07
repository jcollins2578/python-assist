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
    # JSON

    JSON is the text format most web services and many tools use to exchange data. It holds
    objects (Python's dictionaries), arrays (lists), text, numbers, `true`, `false` and
    `null`. `json.dumps` turns Python values into JSON text, and `json.loads` turns the text
    back. Not every Python value survives the trip: pick one to see.
    """)
    return


@app.cell
def _():
    import json
    from datetime import date

    SAMPLES = {
        "a dictionary": {"parcel_id": "P-12", "acres": 3.75, "vacant": True, "owner": None},
        "a list": [1.5, 2.25, 0.4],
        "a tuple": ("R-1", "R-2"),
        "a set": {"R-1", "R-2"},
        "a date": date(2026, 12, 7),
        "dictionary keys that are numbers": {1: "one", 2: "two"},
    }
    return SAMPLES, date, json


@app.cell
def _(SAMPLES, mo):
    sample = mo.ui.dropdown(options=list(SAMPLES), value="a dictionary", label="Python value")
    sample
    return (sample,)


@app.cell
def _(SAMPLES, json, mo, sample):
    _value = SAMPLES[sample.value]
    try:
        _text = json.dumps(_value)
        _back = json.loads(_text)
        _same = "the same value" if _back == _value else "**a different value**"
        _shown = mo.md(
            f"Python: `{_value!r}`\n\nJSON: `{_text}`\n\nRead back: `{_back!r}`, {_same}."
        )
    except TypeError as _error:
        _shown = mo.callout(mo.md(f"`json.dumps` refused it: `TypeError: {_error}`"), kind="warn")
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A tuple comes back as a list, and number keys come back as text: JSON has no tuples, and
    its keys are always text. Sets and dates have no JSON form at all.

    ## Readable output

    `indent` spreads the text over lines, `sort_keys` orders the keys, and
    `ensure_ascii=False` keeps letters such as "ã" as they are instead of `ã` codes.
    """)
    return


@app.cell
def _(mo):
    indent = mo.ui.checkbox(value=True, label="indent=2")
    sort_keys = mo.ui.checkbox(value=False, label="sort_keys=True")
    keep_letters = mo.ui.checkbox(value=False, label="ensure_ascii=False")
    mo.hstack([indent, sort_keys, keep_letters], justify="start")
    return indent, keep_letters, sort_keys


@app.cell
def _(indent, json, keep_letters, mo, sort_keys):
    _record = {"parcel_id": "P-12", "city": "São Paulo", "acres": 3.75, "zonings": ["R-1"]}
    _text = json.dumps(
        _record,
        indent=2 if indent.value else None,
        sort_keys=sort_keys.value,
        ensure_ascii=not keep_letters.value,
    )
    mo.md(f"```json\n{_text}\n```")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Reading JSON that is not quite JSON

    `json.loads` is strict: single quotes, a trailing comma or a comment all stop it with a
    `JSONDecodeError` that names the line and column. Edit the text below.
    """)
    return


@app.cell
def _(mo):
    pasted = mo.ui.text_area(value='{"parcel_id": "P-12", "acres": 3.75,}', label="JSON text")
    pasted
    return (pasted,)


@app.cell
def _(json, mo, pasted):
    try:
        _shown = mo.md(f"Read: `{json.loads(pasted.value)!r}`")
    except json.JSONDecodeError as _error:
        _shown = mo.callout(
            mo.md(f"`{_error.msg}` at line {_error.lineno}, column {_error.colno}."), kind="warn"
        )
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    `json.dumps` calls the function you pass as `default` for any value it cannot handle.
    Finish `encode` below so that a date becomes text such as `"2026-12-07"`, using the
    date's `.isoformat()` method.
    """)
    return


@app.cell
def _():
    def encode(value):
        """Turn a value JSON cannot hold into one it can."""
        raise TypeError(f"cannot store {type(value).__name__} as JSON")

    return (encode,)


@app.cell
def _(date, encode, json, mo):
    try:
        _text = json.dumps({"surveyed": date(2026, 12, 7)}, default=encode)
        _ok = _text == '{"surveyed": "2026-12-07"}'
    except TypeError:
        _ok = False
    if _ok:
        _message = mo.callout(mo.md(f"Right: `{_text}`"), kind="success")
    else:
        _message = mo.callout(mo.md("`encode` does not turn dates into text yet."), kind="info")
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Read and write JSON files with `encoding="utf-8"` and `indent=2`, so they read well in
      git diffs.
    - Check what you load: a web service can leave out a key or send `null`.
    - `uv run python -m json.tool file.json` prints any JSON file neatly.
    """)
    return


if __name__ == "__main__":
    app.run()
