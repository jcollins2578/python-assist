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
    # Virtual environments

    A **virtual environment** is a folder, usually `.venv` in the project, holding a Python
    and the packages one project needs. Each project gets its own, so one project can use a
    new version of a package while another keeps an old one, and nothing touches the Python
    that came with another program. `uv sync` and `uv run` create and update it for you.
    """)
    return


@app.cell
def _(mo):
    import shutil
    import sys
    from importlib import metadata

    _in_venv = sys.prefix != sys.base_prefix
    _rows = [
        ("This notebook's Python", f"`{sys.executable}`"),
        ("Python version", f"`{sys.version.split()[0]}`"),
        ("Inside a virtual environment?", "yes" if _in_venv else "no"),
        ("The environment's folder (`sys.prefix`)", f"`{sys.prefix}`"),
        ("The Python it was made from (`sys.base_prefix`)", f"`{sys.base_prefix}`"),
        ("`python` on your PATH", f"`{shutil.which('python') or 'none found'}`"),
    ]
    _lines = ["| | |", "| --- | --- |"] + [f"| {_label} | {_value} |" for _label, _value in _rows]
    mo.md("\n".join(_lines))
    return metadata, shutil, sys


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Compare the first and the last line. The `python` on your PATH may belong to another
    program entirely: on some computers it is the one that comes with Inkscape or QGIS. That
    is why the lessons run everything through `uv run`, which always picks the project's own
    environment.

    ## What is installed here

    Every package in an environment records its name and version, and
    `importlib.metadata` reads them.
    """)
    return


@app.cell
def _(metadata, mo):
    installed = {
        (_dist.metadata["Name"] or "").lower(): _dist.version for _dist in metadata.distributions()
    }
    mo.md(f"This environment holds **{len(installed)}** packages.")
    return (installed,)


@app.cell
def _():
    watch_list = ["marimo", "pytest", "rich"]
    return (watch_list,)


@app.cell
def _(installed, mo, watch_list):
    _lines = ["| Package | Version here |", "| --- | --- |"]
    for _name in watch_list:
        _lines.append(f"| `{_name}` | {installed.get(_name.lower(), 'not installed')} |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    1. Add `typer` and `pyyaml` to `watch_list`, and see which versions this environment has.
    2. Add a package you have not installed, such as `pandas`. In a project you would add it
       with `uv add pandas`, which installs it into that project's environment only.
    """)
    return


@app.cell
def _(installed, mo, watch_list):
    _wanted = {"typer", "pyyaml"}
    if _wanted <= {_name.lower() for _name in watch_list}:
        _versions = ", ".join(f"{_name} {installed.get(_name, '?')}" for _name in sorted(_wanted))
        _message = mo.callout(mo.md(f"Right: {_versions}."), kind="success")
    else:
        _message = mo.callout(
            mo.md("Add `typer` and `pyyaml` to `watch_list` for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Let uv manage `.venv`: `uv sync` makes it match `pyproject.toml` and `uv.lock`, and
      `uv run` syncs it before each command.
    - Never commit `.venv`; `pyassist new` lists it in `.gitignore`. It can always be rebuilt.
    - If something seems installed but cannot be imported, check which Python runs:
      `uv run python -c "import sys; print(sys.executable)"`.
    - QGIS plugins are the exception: they run on QGIS's own Python, not on a `.venv`.
    """)
    return


if __name__ == "__main__":
    app.run()
