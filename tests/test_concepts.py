"""pyassist concepts: the Python ideas a file uses, read with ast so nothing runs."""

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from python_assist import concepts
from python_assist.cli import app
from python_assist.content import packaged

runner = CliRunner()
ROOT = Path(__file__).resolve().parents[1]

SAMPLE = """import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler
import urllib.request
from dataclasses import dataclass
from enum import StrEnum
import functools


class Zoning(StrEnum):
    RESIDENTIAL = "R-1"


@dataclass
class Parcel:
    parcel_id: str
    acres: float


@functools.cache
def area(parcel: Parcel) -> float:
    return parcel.acres * 43_560


def read(path):
    try:
        with open(path, encoding="utf-8") as handle:
            rows = [line.strip() for line in handle]
    except OSError:
        raise
    first, *rest = rows
    for row in rows[1:]:
        yield f"{row}!"


def counter():
    count = 0

    def bump():
        nonlocal count
        count += 1
        return count

    return bump


async def fetch(url):
    return await something(url)


if __name__ == "__main__":
    print({"a": 1}, {1, 2}, lambda value: value)
"""


def first_lines() -> dict[str, int]:
    return {use.concept: use.lines[0] for use in concepts.scan(SAMPLE)}


def test_imports_point_at_their_notebooks():
    found = first_lines()
    assert found["modules"] == 1
    assert found["json"] == 1
    assert found["files"] == 2
    assert found["web-api"] == 3
    assert found["http-requests"] == 4
    assert found["dataclasses"] == 5
    assert found["enums"] == 6
    assert found["decorators"] == 7


def test_the_longest_dotted_prefix_wins():
    assert concepts.module_concept("http.server") == "web-api"
    assert concepts.module_concept("http.client") == "http-requests"
    assert concepts.module_concept("urllib.request") == "http-requests"
    assert concepts.module_concept("xml.etree") is None


def test_classes_dataclasses_and_enums():
    found = first_lines()
    assert found["classes"] == 10
    lines = {use.concept: use.lines for use in concepts.scan(SAMPLE)}
    assert 14 in lines["dataclasses"]  # the @dataclass line
    assert 10 in lines["enums"]


def test_functions_hints_and_decorators():
    lines = {use.concept: use.lines for use in concepts.scan(SAMPLE)}
    assert 21 in lines["functions"]
    assert 21 in lines["type-hints"]
    assert 20 in lines["decorators"]


def test_errors_files_generators_and_more():
    found = first_lines()
    for concept in ("errors", "context-managers", "comprehensions", "generators", "strings"):
        assert concept in found, concept
    assert found["tuples-sets"] <= 31
    assert found["lists"] <= 32
    assert found["loops"] <= 32


def test_closures_async_and_the_main_check():
    lines = {use.concept: use.lines for use in concepts.scan(SAMPLE)}
    assert 40 in lines["closures"]
    assert 47 in lines["async"]
    assert 51 in lines["modules"]


def test_concepts_come_in_order_of_first_use():
    uses = concepts.scan(SAMPLE)
    assert [use.lines[0] for use in uses] == sorted(use.lines[0] for use in uses)


def test_every_concept_has_a_notebook():
    notebooks = {notebook.id for notebook in packaged().notebooks}
    assert concepts.ALL_CONCEPTS <= notebooks, concepts.ALL_CONCEPTS - notebooks


def test_invalid_python_is_a_syntax_error():
    try:
        concepts.scan("def broken(:\n")
    except SyntaxError:
        return
    raise AssertionError("expected a SyntaxError")


def test_the_command_lists_notebooks_and_lessons(tmp_path):
    path = tmp_path / "sample.py"
    path.write_text(SAMPLE, encoding="utf-8")
    result = runner.invoke(app, ["concepts", str(path)], env={"COLUMNS": "160"})
    assert result.exit_code == 0, result.output
    assert "Python concepts" in result.output
    assert "Decorators" in result.output
    assert "pyassist explore decorators" in result.output
    assert "py-10" in result.output  # the first lesson with the dataclasses notebook


def test_the_command_reads_a_real_file():
    result = runner.invoke(
        app, ["concepts", str(ROOT / "src" / "python_assist" / "cli.py")], env={"COLUMNS": "160"}
    )
    assert result.exit_code == 0, result.output
    assert "Command-line tools" in result.output  # cli.py imports typer


def test_the_command_explains_bad_input(tmp_path):
    broken = tmp_path / "broken.py"
    broken.write_text("def broken(:\n", encoding="utf-8")
    result = runner.invoke(app, ["concepts", str(broken)])
    assert result.exit_code == 1
    assert "not valid Python" in result.output
    missing = runner.invoke(app, ["concepts", str(tmp_path / "missing.py")])
    assert missing.exit_code == 2
