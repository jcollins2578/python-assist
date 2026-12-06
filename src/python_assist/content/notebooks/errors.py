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
    # Errors and tracebacks

    An error is a message, not a disaster. Python stops and prints a **traceback**. Read
    it from the **bottom**: the last line says what went wrong, and the lines above it say
    where.
    """)
    return


@app.cell
def _():
    import traceback

    failing_code = {
        "NameError": "total = subtotal + 5",
        "TypeError": 'label = "Parcel " + 12',
        "ValueError": 'acres = float("3.75 acres")',
        "KeyError": 'parcel = {"id": "P-12"}\nzoning = parcel["zoning"]',
        "IndexError": 'streets = ["Main", "Oak"]\nthird = streets[2]',
        "ZeroDivisionError": "price_per_foot = 250000 / 0",
    }

    explanations = {
        "NameError": "A name is used before anything was assigned to it. Check the "
        "spelling, and that the line that defines it ran first.",
        "TypeError": "Two values whose types do not mix, here text plus a number. "
        "Convert one of them: `str(12)`, or `int(text)`.",
        "ValueError": "The type is right but the value is not: `float()` cannot read the "
        "word acres. Clean the text first.",
        "KeyError": "The dictionary has no such key. Use `parcel.get('zoning')`, or check "
        "with `'zoning' in parcel` first.",
        "IndexError": "Nothing at that position: a list of two items has positions 0 and "
        "1. Check `len()` first.",
        "ZeroDivisionError": "Division by zero. Check the number you divide by.",
    }

    def traceback_text(code: str) -> str:
        """Run a short snippet and return the traceback it raises, as Python prints it."""
        try:
            exec(compile(code, "example.py", "exec"), {})
        except Exception as error:
            source = code.splitlines()
            lines = ["Traceback (most recent call last):"]
            for frame in traceback.extract_tb(error.__traceback__):
                if frame.filename == "example.py":
                    lines.append(f'  File "example.py", line {frame.lineno}, in <module>')
                    lines.append(f"    {source[frame.lineno - 1].strip()}")
            lines.append(f"{type(error).__name__}: {error}")
            return "\n".join(lines)
        return "No error."

    return explanations, failing_code, traceback, traceback_text


@app.cell
def _(failing_code, mo):
    which = mo.ui.dropdown(options=list(failing_code), value="TypeError", label="Show me a")
    which
    return (which,)


@app.cell
def _(explanations, failing_code, mo, traceback_text, which):
    _code = failing_code[which.value]
    mo.md(
        "\n".join(
            [
                "The code:",
                "",
                "```python",
                _code,
                "```",
                "",
                "What Python prints:",
                "",
                "```text",
                traceback_text(_code),
                "```",
                "",
                f"**What it means:** {explanations[which.value]}",
            ]
        )
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Handling errors with try and except

    Catch an error only where you can do something sensible about it, and name the error
    you expect. Here, text that cannot be read as a number becomes `None` instead of
    stopping the program.
    """)
    return


@app.cell
def _():
    def parse_acres(text: str) -> float | None:
        """Read acres from text such as "3.75"; return None if it is not a number."""
        try:
            return float(text)
        except ValueError:
            return None

    return (parse_acres,)


@app.cell
def _(mo, parse_acres):
    _inputs = ["3.75", " 12 ", "3.75 acres", "", "n/a"]
    _lines = ["| Text | parse_acres(text) |", "| --- | --- |"]
    for _text in _inputs:
        _lines.append(f"| `{_text!r}` | `{parse_acres(_text)!r}` |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Raising your own errors

    When a function gets a value it cannot work with, raise an error with a clear message:
    `raise ValueError("square_feet must be more than zero")`. A clear message now saves an
    hour of puzzling later.

    ## Try this

    1. Pick each error in the drop-down and read its traceback from the bottom up.
    2. Change `parse_acres` so `"3.75 acres"` gives `3.75`. Hint: remove the word with
       `.replace()` before converting.
    """)
    return


@app.cell
def _(mo, parse_acres):
    if parse_acres("3.75 acres") == 3.75:
        _message = mo.callout(
            mo.md('Right: `parse_acres("3.75 acres")` is `3.75`.'), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md('`parse_acres("3.75 acres")` still gives `None`. Change it for task 2.'),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - While developing, let errors show: they point at the problem.
    - Catch specific errors at the edges of your program, where files and user input
      come in. Never hide them with a bare `except: pass`.
    - Stuck? Give Claude Code the code and the whole traceback, for example with
      `@file` in a session, and ask what the last line means.
    """)
    return


if __name__ == "__main__":
    app.run()
