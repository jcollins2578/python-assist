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
    # Command-line tools

    When you type `uv run python report.py parcels.csv --zoning R-1`, the words after the
    script's name arrive in `sys.argv` as a list of text. `argparse`, in the standard
    library, turns that list into named values, checks it, and writes `--help` for you.
    """)
    return


@app.cell
def _():
    import argparse
    import contextlib
    import io
    import shlex

    def make_parser() -> argparse.ArgumentParser:
        """The parser for a small parcel report tool."""
        parser = argparse.ArgumentParser(
            prog="report", description="Total the acres in a parcels CSV file."
        )
        parser.add_argument("csv_file", help="a CSV file with parcel_id, acres and zoning")
        parser.add_argument("--zoning", help="keep only the parcels with this zoning")
        parser.add_argument("--json", action="store_true", help="print the summary as JSON")
        parser.add_argument(
            "--min-acres", type=float, default=0.0, help="leave out smaller parcels"
        )
        return parser

    return argparse, contextlib, io, make_parser, shlex


@app.cell
def _(mo):
    command_line = mo.ui.dropdown(
        options=[
            "report parcels.csv",
            "report parcels.csv --zoning R-1",
            "report parcels.csv --json --min-acres 1.5",
            "report --zoning R-1",
            "report parcels.csv --min-acres two",
            "report parcels.csv --colour red",
        ],
        value="report parcels.csv --zoning R-1",
        label="Command line",
    )
    command_line
    return (command_line,)


@app.cell
def _(command_line, contextlib, io, make_parser, mo, shlex):
    _words = shlex.split(command_line.value)[1:]
    _errors = io.StringIO()
    try:
        with contextlib.redirect_stderr(_errors):
            _args = make_parser().parse_args(_words)
        _lines = [f"`sys.argv[1:]` is `{_words}`", "", "| Name | Value |", "| --- | --- |"]
        _lines += [f"| `args.{_name}` | `{_value!r}` |" for _name, _value in vars(_args).items()]
        _shown = mo.md("\n".join(_lines))
    except SystemExit as _exit:
        _shown = mo.callout(
            mo.md(
                f"`sys.argv[1:]` is `{_words}`. argparse stopped with exit code "
                f"`{_exit.code}` and printed:\n\n```text\n{_errors.getvalue().strip()}\n```"
            ),
            kind="warn",
        )
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The help, written for you

    `--min-acres` became `args.min_acres`: dashes turn into underscores. `type=float`
    converted the text, and refused `two`. The help text below comes straight from the
    parser.
    """)
    return


@app.cell
def _(make_parser, mo):
    mo.md(f"```text\n{make_parser().format_help()}\n```")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## main(argv) and exit codes

    Put the parsing in a `main(argv=None)` function. `parser.parse_args(argv)` reads
    `sys.argv` when `argv` is `None`, so a test can call `main(["parcels.csv", "--json"])`
    without a command line. `main` returns `0` for success and another number for a problem,
    and `raise SystemExit(main())` hands that number to PowerShell, which shows it in
    `$LASTEXITCODE`. argparse itself exits with `2` for a bad command line.

    ## Try this

    1. In `make_parser`, add an option `--limit` with `type=int` and `default=10`, and its
       help text. Watch it appear in the help.
    2. Choose the command line with `--colour red`. What does argparse say, and which exit
       code does it use?
    """)
    return


@app.cell
def _(make_parser, mo):
    _help = make_parser().format_help()
    if "--limit" in _help:
        _message = mo.callout(mo.md("Right: `--limit` is in the help now."), kind="success")
    else:
        _message = mo.callout(
            mo.md("The parser has no `--limit` option yet. Add it for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Keep `main` short: read the arguments, call your functions, print, return an exit
      code. The real work lives in functions you can test on their own.
    - Print results to standard output and problems to standard error.
    - When a tool grows beyond a few options, look at Typer, which builds the parser from
      your function's type hints. Python Assist itself uses it.
    """)
    return


if __name__ == "__main__":
    app.run()
