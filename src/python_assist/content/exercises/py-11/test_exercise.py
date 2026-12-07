"""Checks for exercise py-11. Each docstring says, in plain words, what is expected.

Your tests in test_area.py run in a separate folder against the real area.py, then against
copies of it with one bug each. Good tests pass on the real one and fail on every copy.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
REAL = (HERE / "area.py").read_text(encoding="utf-8")


def with_bug(old: str, new: str) -> str:
    """A copy of area.py with one change."""
    assert old in REAL, f"area.py should contain {old!r}: get a fresh copy with pyassist check"
    return REAL.replace(old, new)


def run_your_tests(area_source: str, folder: Path) -> tuple[int, str]:
    """Run your test_area.py against this area.py; give pytest's exit code and last lines."""
    shutil.copyfile(HERE / "test_area.py", folder / "test_area.py")
    (folder / "area.py").write_text(area_source, encoding="utf-8")
    (folder / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    env = {key: value for key, value in os.environ.items() if key != "PYASSIST_CHECK_REPORT"}
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_area.py"],
        cwd=folder,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-8:])
    return result.returncode, tail


def could_not_run(code: int, tail: str) -> str:
    if code == 5:
        return "No tests found: write functions whose names start with test_."
    return "Your tests could not run:\n" + tail


@pytest.fixture(scope="module")
def on_the_real_code(tmp_path_factory):
    return run_your_tests(REAL, tmp_path_factory.mktemp("real"))


def must_catch(bug: str, on_the_real_code, tmp_path) -> None:
    real_code, _ = on_the_real_code
    if real_code != 0:
        pytest.fail("First make your tests pass on the real area.py.")
    code, tail = run_your_tests(bug, tmp_path)
    if code == 0:
        pytest.fail("Your tests still pass with this bug in area.py. Add a test that notices it.")
    if code != 1:
        pytest.fail(could_not_run(code, tail))


def test_your_tests_pass_on_the_real_code(on_the_real_code):
    """Your tests pass on the real area.py."""
    code, tail = on_the_real_code
    if code == 1:
        pytest.fail("Some of your tests fail on the real area.py:\n" + tail)
    if code != 0:
        pytest.fail(could_not_run(code, tail))


def test_catch_a_wrong_factor(on_the_real_code, tmp_path):
    """Your tests catch 43,650 square feet per acre instead of 43,560."""
    bug = with_bug("SQUARE_FEET_PER_ACRE = 43_560", "SQUARE_FEET_PER_ACRE = 43_650")
    must_catch(bug, on_the_real_code, tmp_path)


def test_catch_negative_acres_let_through(on_the_real_code, tmp_path):
    """Your tests catch an acres_to_square_feet that accepts negative acres."""
    bug = with_bug('    if acres < 0:\n        raise ValueError("acres cannot be negative")\n', "")
    must_catch(bug, on_the_real_code, tmp_path)


def test_catch_a_price_that_is_not_rounded(on_the_real_code, tmp_path):
    """Your tests catch a price_per_acre that forgets to round to cents."""
    bug = with_bug("return round(price / acres, 2)", "return price / acres")
    must_catch(bug, on_the_real_code, tmp_path)


def test_catch_a_division_the_wrong_way_round(on_the_real_code, tmp_path):
    """Your tests catch a price_per_acre that divides the acres by the price."""
    bug = with_bug("return round(price / acres, 2)", "return round(acres / price, 2)")
    must_catch(bug, on_the_real_code, tmp_path)


def test_catch_zero_acres_let_through(on_the_real_code, tmp_path):
    """Your tests catch a price_per_acre that lets zero acres through."""
    bug = with_bug("if acres <= 0:", "if acres < 0:")
    must_catch(bug, on_the_real_code, tmp_path)
