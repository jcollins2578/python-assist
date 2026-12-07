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
    # Running other programs

    Python can start other programs, wait for them, and read what they print, with
    `subprocess.run`. Pass the command as a **list** of words, not one string: then no shell
    is involved, and a file name with spaces or quotes in it cannot be misread. This notebook
    runs Python itself as the other program, so it works on any computer.
    """)
    return


@app.cell
def _():
    import shutil
    import subprocess
    import sys

    return shutil, subprocess, sys


@app.cell
def _(mo):
    code = mo.ui.text(
        value="print(sum([1.5, 2.25, 0.4]))", label="Python code to run", full_width=True
    )
    code
    return (code,)


@app.cell
def _(code, mo, subprocess, sys):
    _result = subprocess.run(
        [sys.executable, "-c", code.value],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    mo.md(
        f"`subprocess.run([sys.executable, '-c', ...])` finished with exit code "
        f"**{_result.returncode}**.\n\nIt printed:\n\n```text\n{_result.stdout or '(nothing)'}\n```\n\n"
        f"Its errors:\n\n```text\n{_result.stderr.strip() or '(none)'}\n```"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The options that matter

    | Option | Does |
    | --- | --- |
    | `capture_output=True` | keeps what it prints, in `.stdout` and `.stderr`, instead of showing it |
    | `text=True` | gives you text instead of bytes |
    | `check=True` | raises `CalledProcessError` when the exit code is not 0 |
    | `timeout=30` | stops waiting after 30 seconds, with `TimeoutExpired` |
    | `cwd=folder` | runs it in another folder |

    Change the code above to `raise SystemExit(3)`, or to an error, and watch the exit code.

    ## Finding the program

    `shutil.which` finds a program on your PATH, the same way PowerShell does. Use the path it
    returns, so you know which program you run.
    """)
    return


@app.cell
def _(mo, shutil):
    _rows = [
        f"| `{_name}` | `{shutil.which(_name) or 'not found'}` |"
        for _name in ("git", "uv", "python")
    ]
    mo.md("| Program | Found at |\n| --- | --- |\n" + "\n".join(_rows))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    PowerShell commands such as `Get-ChildItem` are not programs on their own: run them through
    `powershell.exe`, as `["powershell", "-NoProfile", "-Command", "Get-ChildItem"]`. And never
    pass `shell=True` with text that came from a user: the shell would run anything hidden
    in it.

    ## Try this

    `python_version` below already runs this notebook's Python with `--version`. Finish it so
    it returns what that printed, without the line break at the end, such as
    `"Python 3.14.6"`.
    """)
    return


@app.cell
def _(subprocess, sys):
    def python_version() -> str:
        """Run this notebook's Python with --version and return what it prints."""
        subprocess.run([sys.executable, "--version"], capture_output=True, text=True, check=False)
        return ""  # keep what subprocess.run gives back, and return its stdout, stripped

    return (python_version,)


@app.cell
def _(mo, python_version, sys):
    _expected = f"Python {sys.version.split()[0]}"
    _got = python_version()
    if _got == _expected:
        _message = mo.callout(mo.md(f"Right: `{_got}`."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`python_version()` gives `{_got!r}`; expected `{_expected}`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Always pass a list, set a `timeout`, and decide whether a failure should raise
      (`check=True`) or be handled through `returncode`.
    - Name the encoding when the output may hold accents: `encoding="utf-8"` instead of
      `text=True`.
    - Python Assist itself runs pytest, marimo, uv and git this way: read `runner.py` and
      `practice.py` in its source.
    """)
    return


if __name__ == "__main__":
    app.run()
