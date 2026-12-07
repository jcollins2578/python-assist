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
    # Terminal interfaces

    A command-line tool talks to people through the terminal. **Rich** gives that output
    colour, tables and progress bars, and works on Windows. Python Assist uses it for every
    command you run. Below, Rich draws into a recording console, so its output can be shown
    here just as a terminal would show it.
    """)
    return


@app.cell
def _():
    import io

    from rich.console import Console
    from rich.table import Table

    PARCELS = [
        ("P-0012", 3.75, "R-2"),
        ("P-0013", 0.40, "R-1"),
        ("P-0014", 12.00, "AG"),
        ("P-0016", 2.25, "R-2"),
        ("P-0017", 0.85, "C-1"),
    ]

    def show(*renderables) -> str:
        """Draw Rich output as a terminal 80 columns wide, and return it as HTML."""
        console = Console(
            file=io.StringIO(),
            record=True,
            width=80,
            force_terminal=True,
            color_system="truecolor",
        )
        for renderable in renderables:
            console.print(renderable)
        return console.export_html(
            inline_styles=True,
            code_format='<pre style="font-family: monospace; line-height: 1.35">{code}</pre>',
        )

    return Console, PARCELS, Table, io, show


@app.cell
def _(mo):
    rows = mo.ui.slider(1, 5, value=4, label="Parcels to show")
    highlight = mo.ui.dropdown(
        options=["none", "R-2", "AG", "C-1"], value="R-2", label="Highlight zoning"
    )
    mo.hstack([rows, highlight], justify="start")
    return highlight, rows


@app.cell
def _(Table):
    def make_table(parcels, highlight: str = "none") -> Table:
        """A table of parcels, with the rows of one zoning in bold yellow."""
        table = Table(title="Parcels", title_justify="left")
        table.add_column("Parcel", style="cyan", no_wrap=True)
        table.add_column("Acres", justify="right")
        table.add_column("Zoning")
        for parcel_id, acres, zoning in parcels:
            style = "bold yellow" if zoning == highlight else None
            table.add_row(parcel_id, f"{acres:.2f}", zoning, style=style)
        return table

    return (make_table,)


@app.cell
def _(PARCELS, highlight, make_table, mo, rows, show):
    _total = sum(acres for _, acres, _ in PARCELS[: rows.value])
    mo.Html(
        show(
            make_table(PARCELS[: rows.value], highlight.value),
            f"[green]Total:[/green] [bold]{_total:.2f}[/bold] acres",
            "[red]Errors[/red] stand out, and [link=https://rich.readthedocs.io]links[/link] work.",
        )
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What Rich gives you

    - **Markup** in square brackets: `"[bold red]Stopped:[/bold red] no such file"`.
    - **Tables** with aligned, styled columns, as above.
    - **Progress bars**: `for row in track(rows, description="Reading"):` from `rich.progress`.
    - **Pretty tracebacks**: `from rich.traceback import install; install()`.
    - It notices when output goes to a file instead of a terminal, and leaves the colour out.

    For the commands and options themselves, **Typer** builds a command line from a function's
    type hints, with Rich's help pages; for full-screen programs with windows and mouse
    support, there is **Textual**. A simple desktop window needs only `tkinter`, which comes
    with Python.

    ## Try this

    Give `make_table` a fourth column, `Square feet`, right-aligned, showing `acres * 43_560`
    with thousands separators, such as `163,350`.
    """)
    return


@app.cell
def _(PARCELS, make_table, mo):
    _table = make_table(PARCELS[:1])
    _headers = [str(_column.header) for _column in _table.columns]
    if "Square feet" in _headers and "163,350" in [
        str(_cell) for _cell in _table.columns[-1]._cells
    ]:
        _message = mo.callout(mo.md("Right: the table shows square feet too."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"The columns are `{_headers}`; add `Square feet`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - `uv add rich`, then make one `Console()` and print through it.
    - Keep the output for people readable and short; offer `--json` for other programs, as
      you did in py-12.
    - Print errors in red to standard error with `Console(stderr=True)`, so they never mix
      with the output another program might read.
    """)
    return


if __name__ == "__main__":
    app.run()
