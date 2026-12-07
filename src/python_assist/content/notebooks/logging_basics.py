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
    # Logging

    `print` is fine while you try things out. A program that others run needs **logging**:
    each message has a level, from `DEBUG` detail to `ERROR`, and one setting decides how
    much is shown and where it goes, without touching the code that logs. Choose a level
    and watch which messages get through.
    """)
    return


@app.cell
def _():
    import io
    import logging

    return io, logging


@app.cell
def _(mo):
    level = mo.ui.dropdown(
        options=["DEBUG", "INFO", "WARNING", "ERROR"], value="INFO", label="Show messages from"
    )
    message_format = mo.ui.text(
        value="%(levelname)s %(name)s: %(message)s", label="Format", full_width=True
    )
    mo.vstack([level, message_format])
    return level, message_format


@app.cell
def _(io, level, logging, message_format, mo):
    _output = io.StringIO()
    log = logging.getLogger("parcels.import")
    log.handlers.clear()
    log.propagate = False
    _handler = logging.StreamHandler(_output)
    _handler.setFormatter(logging.Formatter(message_format.value))
    log.addHandler(_handler)
    log.setLevel(level.value)

    log.debug("opened %s", "parcels.csv")
    log.info("read %d parcels", 12)
    log.warning("parcel %s has no zoning; using %r", "P-07", "unzoned")
    try:
        float("")
    except ValueError:
        log.exception("could not read the acres of P-07")
    log.error("gave up on %d rows", 1)

    mo.md(f"```text\n{_output.getvalue() or '(nothing at this level)'}\n```")
    return (log,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What the code above does

    - `logging.getLogger("parcels.import")` gets a named logger. In a module, use
      `logging.getLogger(__name__)`, so each message says which module sent it.
    - `log.info("read %d parcels", 12)` fills in the values only if the message is shown;
      an f-string would build the text every time, even when the level hides it.
    - `log.exception(...)`, inside an `except` block, adds the traceback.
    - The handler decides where messages go (the screen, a file), and the formatter how they
      look. Set them up once, where the program starts.

    ## Try this

    Change the format so every line starts with the time, using `%(asctime)s`.
    """)
    return


@app.cell
def _(log, mo):
    _formats = [_h.formatter._fmt for _h in log.handlers if _h.formatter]
    if any("%(asctime)s" in _f and _f.index("%(asctime)s") == 0 for _f in _formats):
        _message = mo.callout(mo.md("Right: each line starts with the time."), kind="success")
    else:
        _message = mo.callout(mo.md("Put `%(asctime)s` at the start of the format."), kind="info")
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Log at `INFO` what a person running the program wants to know, and at `DEBUG` what you
      want only while you investigate.
    - Never log passwords or keys; log that one was found, not its value.
    - `pyassist add logging` adds a tested `setup_logging` and `get_logger` to a project.
    """)
    return


if __name__ == "__main__":
    app.run()
