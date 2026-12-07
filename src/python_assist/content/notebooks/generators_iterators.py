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
    # Iterators and generators

    A `for` loop asks its object for one value at a time. A **generator** is a function that
    hands out values one at a time with `yield`, pausing in between. Nothing is worked out
    until it is asked for, so a generator can stream a huge file, or never end at all.
    """)
    return


@app.cell
def _():
    import itertools
    import sys

    def numbered_parcels(log: list[str]):
        """Hand out parcel ids one at a time, noting each one as it is made."""
        number = 1
        while True:
            log.append(f"made P-{number:04d}")
            yield f"P-{number:04d}"
            number += 1

    return itertools, numbered_parcels, sys


@app.cell
def _(mo):
    take = mo.ui.slider(1, 10, value=3, label="Values to take from an endless generator")
    take
    return (take,)


@app.cell
def _(itertools, mo, numbered_parcels, take):
    _log: list[str] = []
    _taken = list(itertools.islice(numbered_parcels(_log), take.value))
    mo.md(
        f"Took `{_taken}`.\n\nThe generator made only what was asked for: `{_log}`. "
        "It would happily go on forever, because nothing asks for more."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Lists hold everything; generators hold one at a time

    A list comprehension builds every value at once. Swap the square brackets for round
    ones and you get a **generator expression**, which makes them as you go.
    """)
    return


@app.cell
def _(mo, sys):
    _as_list = [number * 2 for number in range(1_000_000)]
    _as_generator = (number * 2 for number in range(1_000_000))
    mo.md(
        f"The list takes **{sys.getsizeof(_as_list):,} bytes**; the generator takes "
        f"**{sys.getsizeof(_as_generator):,}**. Both add up to "
        f"`{sum(_as_list):,}`; the generator just never keeps them all."
    )
    return


@app.cell
def _(itertools, mo):
    _rows = ["R-1", "R-1", "R-2", "AG", "R-1"]
    _grouped_unsorted = [(_key, len(list(_items))) for _key, _items in itertools.groupby(_rows)]
    _grouped_sorted = [
        (_key, len(list(_items))) for _key, _items in itertools.groupby(sorted(_rows))
    ]
    mo.md(
        "Handy tools from `itertools`:\n\n"
        f"- `islice(values, 3)` takes the first three, as above.\n"
        f"- `batched('ABCDEFG', 3)` gives `{list(itertools.batched('ABCDEFG', 3))}`.\n"
        f"- `pairwise([1, 2, 4, 7])` gives `{list(itertools.pairwise([1, 2, 4, 7]))}`.\n"
        f"- `groupby` only groups neighbours: unsorted it gives `{_grouped_unsorted}`, "
        f"sorted first it gives `{_grouped_sorted}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A generator runs once

    Once a generator has handed out its last value it is used up: a second loop over it gets
    nothing. If you need the values twice, keep them in a list, or call the function again.

    ## Try this

    Finish `steps` below: a generator that yields the difference between each value and the
    next, so `list(steps([1, 2, 4, 7]))` is `[1, 2, 3]`. Use `yield`, not a list.
    """)
    return


@app.cell
def _():
    def steps(values):
        """Yield the difference between each value and the next."""
        return iter(())

    return (steps,)


@app.cell
def _(mo, steps):
    import inspect

    _right = list(steps([1, 2, 4, 7])) == [1, 2, 3]
    if _right and inspect.isgeneratorfunction(steps):
        _message = mo.callout(mo.md("Right: `[1, 2, 3]`, one value at a time."), kind="success")
    elif _right:
        _message = mo.callout(
            mo.md("The values are right; now hand them out with `yield`."), kind="info"
        )
    else:
        _message = mo.callout(
            mo.md("Not yet. Loop over `itertools.pairwise(values)` and `yield` each difference."),
            kind="info",
        )
    _message
    return (inspect,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Read big files line by line with `for line in handle:`; a file is an iterator already.
    - Write a generator when a function would build a big list only to loop over it once.
    - Turn a generator into a list only when you need its length, its order reversed, or two
      passes over it.
    """)
    return


if __name__ == "__main__":
    app.run()
