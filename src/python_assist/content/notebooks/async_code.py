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
    # Async code

    Much of a program's time can go on **waiting**: for a web server, a database, a file
    share. `async` code lets one program wait for many things at once. A function defined
    with `async def` can pause at each `await`, and while it waits, others run. It speeds up
    waiting, not calculating.
    """)
    return


@app.cell
def _():
    import asyncio
    import concurrent.futures
    import time

    def run_async(coroutine):
        """Run async code to the end, in a thread of its own, and give back its result."""
        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
            return pool.submit(asyncio.run, coroutine).result()

    async def download(name: str, seconds: float) -> str:
        """Stand in for a download: wait, then say it is done."""
        await asyncio.sleep(seconds)
        return f"{name} done"

    return asyncio, concurrent, download, run_async, time


@app.cell
def _(mo):
    count = mo.ui.slider(1, 8, value=4, label="Downloads")
    seconds = mo.ui.slider(0.1, 0.5, step=0.1, value=0.2, label="Seconds each")
    mo.hstack([count, seconds], justify="start")
    return count, seconds


@app.cell
def _(asyncio, count, download, mo, run_async, seconds, time):
    _names = [f"tile-{number}.json" for number in range(1, count.value + 1)]

    async def _one_after_another() -> list[str]:
        return [await download(name, seconds.value) for name in _names]

    async def _all_at_once() -> list[str]:
        return await asyncio.gather(*(download(name, seconds.value) for name in _names))

    _start = time.perf_counter()
    run_async(_one_after_another())
    _waiting = time.perf_counter() - _start
    _start = time.perf_counter()
    _results = run_async(_all_at_once())
    _together = time.perf_counter() - _start
    mo.md(
        f"One after another: **{_waiting:.2f} s**. All at once with `asyncio.gather`: "
        f"**{_together:.2f} s**, and the results still come back in order: `{_results}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The rules

    - `async def` makes a **coroutine** function. Calling it does not run it; it gives a
      coroutine that something must `await`, or hand to `asyncio.run`.
    - `await` waits for another coroutine, and lets others run in the meantime.
    - `asyncio.gather(...)` runs several at once and gives their results in order.
    - Waiting has to be async all the way down: `time.sleep` or `requests.get` inside an
      `async def` blocks everything. Use `asyncio.sleep`, and an async library such as
      `httpx.AsyncClient`.
    - `async with asyncio.timeout(2):` gives up on anything inside that takes too long.

    ## Try this

    Finish `first_done` so it runs all the downloads at once and returns only the name of
    the one that finishes first. One way: `asyncio.as_completed` hands them over in the
    order they finish.
    """)
    return


@app.cell
def _():
    async def first_done(jobs: dict[str, float]) -> str:
        """The result of whichever download finishes first."""
        # Start download(name, seconds) for each name and seconds in jobs, then use
        # asyncio.as_completed to await the first one to finish, and return its result.
        return ""

    return (first_done,)


@app.cell
def _(first_done, mo, run_async):
    _winner = run_async(first_done({"slow.json": 0.3, "quick.json": 0.05, "middle.json": 0.15}))
    if _winner == "quick.json done":
        _message = mo.callout(mo.md(f"Right: `{_winner}` came first."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`first_done` gives `{_winner!r}`; expected `'quick.json done'`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Reach for async when a program spends its time waiting on many network calls at once.
      For a handful of calls, plain code is simpler.
    - For heavy calculating, async does not help; look at `concurrent.futures` and processes.
    - A script starts its async part with `asyncio.run(main())`. Here, `run_async` does that
      in a separate thread, because the notebook keeps an event loop of its own.
    """)
    return


if __name__ == "__main__":
    app.run()
