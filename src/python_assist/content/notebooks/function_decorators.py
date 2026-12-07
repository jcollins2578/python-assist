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
    # Decorators

    Functions are values: you can pass one to another function, and get a new one back. A
    **decorator** is a function that takes a function and returns a changed version of it.
    Writing `@timed` above a `def` means `function = timed(function)`. You have used them
    already: `@dataclass`, `@pytest.fixture`, `@app.command`.
    """)
    return


@app.cell
def _():
    import functools
    import time

    calls: list[str] = []

    def logged(function):
        """Note every call, with its arguments, in the list calls."""

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            calls.append(f"{function.__name__}{args}")
            return function(*args, **kwargs)

        return wrapper

    @logged
    def square_feet(acres: float) -> float:
        """Convert acres to square feet."""
        return acres * 43_560

    return calls, functools, logged, square_feet, time


@app.cell
def _(calls, mo, square_feet):
    calls.clear()
    _results = [square_feet(1), square_feet(2.5)]
    mo.md(
        f"Results: `{_results}`. Calls noted by the decorator: `{calls}`. Thanks to "
        f"`functools.wraps`, the function still knows its name, `{square_feet.__name__}`, "
        f"and its docstring, `{square_feet.__doc__!r}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A decorator with settings

    `@retry(times=3)` first calls `retry(times=3)`, which returns the decorator. That is why
    such decorators have three layers of `def`. Move the slider: the flaky function below
    fails twice before it works.
    """)
    return


@app.cell
def _(functools):
    def retry(times: int):
        """Try the function up to `times` times while it raises ConnectionError."""

        def decorator(function):
            @functools.wraps(function)
            def wrapper(*args, **kwargs):
                for attempt in range(1, times + 1):
                    try:
                        return function(*args, **kwargs)
                    except ConnectionError:
                        if attempt == times:
                            raise

            return wrapper

        return decorator

    return (retry,)


@app.cell
def _(mo):
    times = mo.ui.slider(1, 5, value=3, label="times")
    times
    return (times,)


@app.cell
def _(mo, retry, times):
    _tries: list[int] = []

    @retry(times=times.value)
    def _flaky_download() -> str:
        _tries.append(len(_tries) + 1)
        if len(_tries) < 3:
            raise ConnectionError("the server did not answer")
        return "parcels.csv downloaded"

    try:
        _outcome = f"**{_flaky_download()}** after {len(_tries)} tries."
    except ConnectionError as _error:
        _outcome = f"Gave up after {len(_tries)} tries: `ConnectionError: {_error}`."
    mo.md(_outcome)
    return


@app.cell
def _(functools, mo, time):
    @functools.cache
    def _slow_lookup(parcel_id: str) -> str:
        time.sleep(0.2)
        return f"{parcel_id}: R-1"

    _start = time.perf_counter()
    for _ in range(5):
        _slow_lookup("P-0012")
    _seconds = time.perf_counter() - _start
    mo.md(
        f"`@functools.cache` remembers results: five lookups of the same parcel took "
        f"{_seconds:.2f} s, not 1.0 s, because only the first one ran."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Finish `count_calls` below: a decorator that counts how many times the function is
    called, in `wrapper.calls`. Start it at `0` with `wrapper.calls = 0` before returning
    the wrapper, and add one on every call.
    """)
    return


@app.cell
def _(functools):
    def count_calls(function):
        """Count the calls in wrapper.calls."""

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            return function(*args, **kwargs)

        return wrapper

    return (count_calls,)


@app.cell
def _(count_calls, mo):
    @count_calls
    def _hello() -> str:
        return "hello"

    for _ in range(3):
        _hello()
    if getattr(_hello, "calls", None) == 3:
        _message = mo.callout(mo.md("Right: three calls counted."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`hello.calls` is `{getattr(_hello, 'calls', 'missing')}`; it should be 3."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Always wrap with `functools.wraps`, or the function loses its name and docstring in
      error messages and help.
    - A decorator suits behaviour that wraps many functions the same way: timing, retries,
      caching, checking permissions.
    - Keep them short. If you need to read the decorator to understand the function, a plain
      function call may be clearer.
    """)
    return


if __name__ == "__main__":
    app.run()
