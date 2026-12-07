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
    # Modules and imports

    Every `.py` file is a **module**. `import` runs a module once and gives you the names it
    defines. The standard library is a large set of modules that come with Python: here are
    the three common ways to import from it.
    """)
    return


@app.cell
def _(mo):
    import math
    import statistics as stats
    import subprocess
    import sys
    import tempfile
    from pathlib import Path

    _examples = [
        ("import math", "math.sqrt(43_560)", round(math.sqrt(43_560), 2)),
        (
            "import statistics as stats",
            "stats.mean([1.5, 2.25, 0.4])",
            stats.mean([1.5, 2.25, 0.4]),
        ),
        ("from pathlib import Path", 'Path("data") / "parcels.csv"', Path("data") / "parcels.csv"),
    ]
    _lines = ["| Import | Then you write | Result |", "| --- | --- | --- |"]
    for _statement, _expression, _result in _examples:
        _lines.append(f"| `{_statement}` | `{_expression}` | `{_result}` |")
    mo.md("\n".join(_lines))
    return Path, math, stats, subprocess, sys, tempfile


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Imported, or run as a script?

    Below is a small module, `parcel_tools.py`. It is saved to a scratch folder and used
    twice: once imported by other code, once run as a script. Python sets the name
    `__name__` to `"__main__"` only when a file runs as a script, so the last two lines run
    only then. Edit the module and both runs update.
    """)
    return


@app.cell
def _(mo):
    module_source = mo.ui.code_editor(
        value='''import sys


def total(values):
    """The sum of texts such as "1.5" and "2"."""
    return sum(float(value) for value in values)


print(f"parcel_tools runs its top-level code; __name__ is {__name__!r}")


def main(argv):
    print(f"sys.argv is {sys.argv}")
    print(f"Total: {total(argv):.2f} acres")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
''',
        language="python",
        label="parcel_tools.py",
    )
    module_source
    return (module_source,)


@app.cell
def _(mo):
    arguments = mo.ui.text(value="1.5 2 0.25", label="Words typed after parcel_tools.py")
    arguments
    return (arguments,)


@app.cell
def _(Path, arguments, module_source, subprocess, sys, tempfile):
    scratch = Path(tempfile.mkdtemp(prefix="pyassist-modules-"))
    (scratch / "parcel_tools.py").write_text(module_source.value, encoding="utf-8")

    def run_python(*words: str) -> subprocess.CompletedProcess[str]:
        """Run Python in the scratch folder, the way PowerShell would."""
        return subprocess.run(
            [sys.executable, *words],
            cwd=scratch,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )

    imported = run_python("-c", "import parcel_tools; print(parcel_tools.total(['1', '2']))")
    as_script = run_python("parcel_tools.py", *arguments.value.split())
    return as_script, imported, run_python, scratch


@app.cell
def _(as_script, imported, mo):
    def _shown(result) -> str:
        _text = (result.stdout + result.stderr).strip() or "(nothing printed)"
        return f"```text\n{_text}\n```\nExit code: `{result.returncode}`"

    mo.hstack(
        [
            mo.md("**Imported:** `import parcel_tools`\n\n" + _shown(imported)),
            mo.md("**As a script:** `python parcel_tools.py ...`\n\n" + _shown(as_script)),
        ],
        widths="equal",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Where Python looks for modules

    `import parcel_tools` worked because the module sits in the folder Python started in.
    After that, Python searches the standard library and then the packages installed in the
    environment: the folders listed in `sys.path`. That is why `uv add` matters: it installs
    a package into the project's environment, where `import` can find it.

    ## Try this

    1. The imported run prints a line it should not. In the module, move the `print` line
       that mentions `__name__` into `main`, so importing prints only the total.
    2. Type a word such as `two` among the arguments. What does the script do, and what
       exit code does it give? How would you make it say which word was wrong?
    """)
    return


@app.cell
def _(imported, mo):
    if "top-level" in imported.stdout:
        _message = mo.callout(
            mo.md("Importing still prints the `__name__` line. Move it into `main` for task 1."),
            kind="info",
        )
    else:
        _message = mo.callout(
            mo.md("Right: importing runs nothing but definitions now."), kind="success"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Keep a module's top level to imports, constants and definitions.
    - Give every script a `main` that returns an exit code, and end the file with
      `if __name__ == "__main__": raise SystemExit(main())`.
    - Run a module inside a project with `uv run python -m package.module`, so its imports
      resolve the same way they do in your tests.
    """)
    return


if __name__ == "__main__":
    app.run()
