"""Checks for exercise py-09. Each docstring says, in plain words, what is expected.

capsys is pytest's way to read what a function printed. The last two checks run your file
the way PowerShell would, in a separate Python process.
"""

import subprocess
import sys
from pathlib import Path

from acreage import main, total

HERE = Path(__file__).parent


def run_python(*arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *arguments],
        cwd=HERE,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


def test_total_adds_the_values():
    """total(["1.5", "2"]) gives 3.5."""
    assert total(["1.5", "2"]) == 3.5


def test_main_prints_the_total(capsys):
    """main(["1.5", "2"]) prints "Total: 3.50 acres" and returns 0."""
    assert main(["1.5", "2"]) == 0
    assert capsys.readouterr().out.strip() == "Total: 3.50 acres"


def test_main_without_values_explains_the_usage(capsys):
    """main([]) prints how to use the script to standard error and returns 2."""
    assert main([]) == 2
    printed = capsys.readouterr()
    assert printed.err.strip()
    assert not printed.out.strip()


def test_main_names_a_bad_value(capsys):
    """main(["1", "two"]) returns 1 and names "two" on standard error."""
    assert main(["1", "two"]) == 1
    assert "two" in capsys.readouterr().err


def test_importing_runs_nothing():
    """Importing acreage prints nothing: the work happens only when it runs as a script."""
    result = run_python("-c", "import acreage")
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""


def test_running_the_file_as_a_script():
    """uv run python acreage.py 1 2.25 prints "Total: 3.25 acres"."""
    result = run_python("acreage.py", "1", "2.25")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "Total: 3.25 acres"
