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
    # Context managers

    `with` sets something up, runs your block, and then always tidies up, even when the
    block fails. You have used it to open files. Write your own for anything that must be
    undone: a temporary setting, a lock, a timer, a database transaction.
    """)
    return


@app.cell
def _():
    import contextlib
    import os
    import time

    class Timer:
        """Time a block of code, and note each step in a list."""

        def __init__(self, events: list[str]) -> None:
            self.events = events

        def __enter__(self) -> "Timer":
            self.events.append("set up: start the clock")
            self.start = time.perf_counter()
            return self

        def __exit__(self, kind, error, trace) -> bool:
            self.seconds = time.perf_counter() - self.start
            outcome = f"failed with {kind.__name__}" if kind else "finished"
            self.events.append(f"tidy up: the block {outcome}")
            return False  # False lets an error carry on, so it is not hidden

    return Timer, contextlib, os, time


@app.cell
def _(mo):
    fail = mo.ui.checkbox(value=False, label="Raise an error inside the with block")
    fail
    return (fail,)


@app.cell
def _(Timer, fail, mo):
    _events: list[str] = []
    try:
        with Timer(_events):
            _events.append("the block runs")
            if fail.value:
                raise ValueError("something went wrong")
            _events.append("the block ends normally")
    except ValueError as _error:
        _events.append(f"the error still reaches the caller: {_error}")
    mo.md("\n".join(f"{_number}. {_event}" for _number, _event in enumerate(_events, 1)))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The short way: @contextmanager

    A generator with one `yield` is all a context manager needs: the code before `yield`
    sets up, the code after it tidies up. Put the `yield` in `try` and the tidying in
    `finally`, so it runs even when the block fails.

    Useful ones are already in the standard library: `open()`, `tempfile.TemporaryDirectory()`,
    `contextlib.chdir(folder)` for a temporary working folder, `contextlib.suppress(...)` to
    ignore one error on purpose, and a `sqlite3` connection, which commits or rolls back.

    ## Try this

    Finish `temporary_env` so that inside the block the environment variable `name` has the
    value `value`, and afterwards it is back the way it was: restored if it existed before,
    removed if it did not.
    """)
    return


@app.cell
def _(contextlib):
    @contextlib.contextmanager
    def temporary_env(name: str, value: str):
        """Set an environment variable for the length of the with block only."""
        yield

    return (temporary_env,)


@app.cell
def _(mo, os, temporary_env):
    _name = "PYASSIST_NOTEBOOK_DEMO"
    os.environ.pop(_name, None)
    try:
        with temporary_env(_name, "inside"):
            _inside = os.environ.get(_name)
        _after = os.environ.get(_name, "removed")
    except Exception:
        _inside, _after = None, "error"
    if _inside == "inside" and _after == "removed":
        _message = mo.callout(mo.md("Right: set inside the block, gone after it."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"Inside the block it was `{_inside}`, and after it `{_after}`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Use `with` for every file, connection and lock, so nothing is left open when an error
      jumps out of the block.
    - Write `@contextmanager` functions for setups you repeat, and test that they tidy up
      after an error too.
    - Tests use the same idea: pytest's `monkeypatch` and `tmp_path` undo their changes after
      each test.
    """)
    return


if __name__ == "__main__":
    app.run()
