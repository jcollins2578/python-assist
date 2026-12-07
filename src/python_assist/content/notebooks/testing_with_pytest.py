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
    # Testing with pytest

    A test is a small function that calls your code and checks the answer with `assert`.
    pytest finds every function whose name starts with `test_`, in files whose names start
    with `test_`, runs them all, and reports which failed. Below, a small module and its
    tests are saved to a scratch folder and pytest runs them for real.
    """)
    return


@app.cell
def _():
    import subprocess
    import sys
    import tempfile
    from pathlib import Path

    AREA = """SQUARE_FEET_PER_ACRE = 43_560


def acres_to_square_feet(acres):
    if acres < 0:
        raise ValueError("acres cannot be negative")
    return acres * SQUARE_FEET_PER_ACRE


def price_per_acre(price, acres):
    if acres <= 0:
        raise ValueError("acres must be more than zero")
    return round(price / acres, 2)
"""

    BUGS = {
        "No bug": ("", ""),
        "Wrong factor (43,650)": ("= 43_560", "= 43_650"),
        "Negative acres let through": ("if acres < 0:", "if False:"),
        "Forgets to round": ("round(price / acres, 2)", "price / acres"),
        "Divides the wrong way round": ("round(price / acres, 2)", "round(acres / price, 2)"),
    }
    return AREA, BUGS, Path, subprocess, sys, tempfile


@app.cell
def _(mo):
    tests = mo.ui.code_editor(
        value="""import pytest
from area import acres_to_square_feet, price_per_acre


def test_one_acre():
    assert acres_to_square_feet(1) == 43_560


def test_negative_acres_are_refused():
    with pytest.raises(ValueError):
        acres_to_square_feet(-1)


@pytest.mark.parametrize("price, acres, expected", [(100_000, 2, 50_000), (90_000, 3, 30_000)])
def test_price_per_acre(price, acres, expected):
    assert price_per_acre(price, acres) == expected
""",
        language="python",
        label="test_area.py",
    )
    tests
    return (tests,)


@app.cell
def _(BUGS, mo):
    bug = mo.ui.dropdown(options=list(BUGS), value="No bug", label="Put a bug in area.py")
    bug
    return (bug,)


@app.cell
def _(AREA, BUGS, Path, subprocess, sys, tempfile):
    def run_tests(test_source: str, bug_name: str) -> subprocess.CompletedProcess[str]:
        """Save area.py, with the chosen bug, and the tests to a new folder; run pytest."""
        folder = Path(tempfile.mkdtemp(prefix="pyassist-testing-"))
        old, new = BUGS[bug_name]
        (folder / "area.py").write_text(AREA.replace(old, new) if old else AREA, encoding="utf-8")
        (folder / "test_area.py").write_text(test_source, encoding="utf-8")
        (folder / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--no-header"],
            cwd=folder,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )

    return (run_tests,)


@app.cell
def _(bug, mo, run_tests, tests):
    _result = run_tests(tests.value, bug.value)
    _verdict = {
        0: "Every test passed.",
        1: "Some tests failed: pytest names each one, with the values it compared.",
        5: "No tests found: test functions must start with `test_`.",
    }.get(_result.returncode, "pytest could not run the tests. Read the last lines.")
    _lines = (_result.stdout + _result.stderr).strip().splitlines()[-14:]
    mo.md(
        f"**{_verdict}** (exit code `{_result.returncode}`)\n\n```text\n"
        + "\n".join(_lines)
        + "\n```"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What the tests above do

    - `assert acres_to_square_feet(1) == 43_560` checks one value. When it fails, pytest
      shows both sides of the `==`.
    - `with pytest.raises(ValueError):` passes only if the code inside raises that error.
    - `@pytest.mark.parametrize` runs one test once for each row of inputs.

    A test that never fails proves nothing. Pick each bug in the drop-down: a good set of
    tests goes red for every one.

    ## Try this

    1. Pick **Forgets to round**. Every test still passes, because no test uses a price that
       does not divide evenly. Add one to the tests, for example
       `assert price_per_acre(100_000, 3) == 33_333.33`.
    2. Pick **No bug** again and make sure your new test passes on the real code.
    """)
    return


@app.cell
def _(mo, run_tests, tests):
    _caught = run_tests(tests.value, "Forgets to round").returncode == 1
    _clean = run_tests(tests.value, "No bug").returncode == 0
    if _caught and _clean:
        _message = mo.callout(
            mo.md("Right: your tests pass on the real code and catch the missing rounding."),
            kind="success",
        )
    elif not _clean:
        _message = mo.callout(
            mo.md("Some tests fail on the real code, with no bug. Fix those first."), kind="warn"
        )
    else:
        _message = mo.callout(
            mo.md("No test catches **Forgets to round** yet. Add one for task 1."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Keep tests in a `tests` folder, one `test_<module>.py` per module, and run them all
      with `uv run pytest`.
    - `uv run pytest -k price` runs only tests with "price" in the name; `--lf` runs again
      just the ones that failed last time; `-x` stops at the first failure.
    - Write a test for every bug you fix, so it cannot come back unnoticed.
    """)
    return


if __name__ == "__main__":
    app.run()
