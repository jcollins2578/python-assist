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
    # Packages and the src layout

    A **package** is a folder of modules with an `__init__.py` file. `uv init --package`
    puts it inside a `src` folder, so your tests import the installed package, the way your
    users will, and never a stray file that happens to sit in the working folder. Below, a
    small package is written to a scratch folder and imported for real.
    """)
    return


@app.cell
def _():
    import os
    import subprocess
    import sys
    import tempfile
    from pathlib import Path

    CONVERT = """SQUARE_FEET_PER_ACRE = 43_560
HECTARES_PER_ACRE = 0.404686


def acres_to_hectares(acres):
    return round(acres * HECTARES_PER_ACRE, 4)
"""

    REPORT = """from .convert import acres_to_hectares


def summary(acres):
    return f"{acres} acres is {acres_to_hectares(acres)} hectares"
"""
    return CONVERT, Path, REPORT, os, subprocess, sys, tempfile


@app.cell
def _(mo):
    init_source = mo.ui.code_editor(
        value='''"""parcel_tools: convert and report on parcels."""

from .convert import acres_to_hectares
''',
        language="python",
        label="src/parcel_tools/__init__.py",
    )
    init_source
    return (init_source,)


@app.cell
def _(CONVERT, Path, REPORT, init_source, tempfile):
    root = Path(tempfile.mkdtemp(prefix="pyassist-packages-"))
    package_folder = root / "src" / "parcel_tools"
    package_folder.mkdir(parents=True)
    (package_folder / "__init__.py").write_text(init_source.value, encoding="utf-8")
    (package_folder / "convert.py").write_text(CONVERT, encoding="utf-8")
    (package_folder / "report.py").write_text(REPORT, encoding="utf-8")
    tree = "\n".join(
        str(path.relative_to(root)).replace("\\", "/") for path in sorted(root.rglob("*.py"))
    )
    return root, tree


@app.cell
def _(mo):
    statement = mo.ui.dropdown(
        options=[
            "from parcel_tools.convert import acres_to_hectares",
            "from parcel_tools import acres_to_hectares",
            "from parcel_tools.report import summary",
            "from parcel_tools import summary",
            "import convert",
        ],
        value="from parcel_tools.convert import acres_to_hectares",
        label="Import statement",
    )
    statement
    return (statement,)


@app.cell
def _(mo, os, root, statement, subprocess, sys, tree):
    _name = statement.value.split()[-1]
    _check = f"{statement.value}\nprint({_name})"
    _result = subprocess.run(
        [sys.executable, "-c", _check],
        cwd=root,
        env={**os.environ, "PYTHONPATH": str(root / "src")},
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    _last = ((_result.stdout or _result.stderr).strip().splitlines() or ["(nothing)"])[-1]
    mo.md(
        f"The package, with `src` on the import path:\n\n```text\n{tree}\n```\n\n"
        f"`{statement.value}` gives:\n\n```text\n{_last}\n```"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What happened

    - `parcel_tools.convert` names the module `convert.py` inside the package.
    - `__init__.py` runs when the package is imported. Importing a name there, as it does
      with `acres_to_hectares`, lets users write the shorter `from parcel_tools import ...`.
    - In `report.py`, `from .convert import ...` is a **relative import**: the dot means "this
      package".
    - `import convert` fails: `convert.py` is not on the import path by itself; it belongs
      to the package.

    ## Try this

    1. Make `from parcel_tools import summary` work, by importing `summary` from `.report`
       in `__init__.py` above.
    2. Then choose that statement in the drop-down.
    """)
    return


@app.cell
def _(init_source, mo):
    if "summary" in init_source.value and ".report" in init_source.value:
        _message = mo.callout(
            mo.md("Right: `__init__.py` now offers `summary` as well."), kind="success"
        )
    else:
        _message = mo.callout(
            mo.md("`__init__.py` does not import `summary` yet. Add it for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Keep one job per module: `convert.py`, `report.py`, `cli.py`.
    - Put in `__init__.py` only the names users should reach easily, and keep it short.
    - Use relative imports inside the package, and absolute ones in your tests:
      `from parcel_tools.report import summary`.
    - `uv run` installs the project into its environment, which is what makes the `src`
      folder importable in your tests and scripts.
    """)
    return


if __name__ == "__main__":
    app.run()
