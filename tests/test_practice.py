from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from python_assist import practice
from python_assist.content import Exercise, packaged

CONTENT = packaged()
EXERCISES = list(CONTENT.exercises.values())


def run_with(exercise: Exercise, source: Path, tmp_path: Path, timeout: float = 60):
    """Check ``source`` as if it were the learner's file for ``exercise``."""
    folder = tmp_path / exercise.id
    folder.mkdir()
    shutil.copyfile(source, folder / exercise.module)
    shutil.copyfile(exercise.tests, folder / exercise.test_name)
    for name in exercise.support:
        shutil.copyfile(exercise.folder / name, folder / name)
    (folder / "pytest.ini").write_text(practice.PYTEST_INI, encoding="utf-8")
    return practice.run_checks(folder, folder / exercise.test_name, timeout)


@pytest.mark.parametrize("exercise", EXERCISES, ids=lambda exercise: exercise.id)
def test_gate_every_starter_fails(exercise, tmp_path):
    report = run_with(exercise, exercise.starter, tmp_path)
    assert not report.problem, report.problem
    assert report.total > 0
    assert report.passed_count < report.total


@pytest.mark.parametrize("exercise", EXERCISES, ids=lambda exercise: exercise.id)
def test_gate_every_reference_solution_passes(exercise, tmp_path):
    report = run_with(exercise, exercise.reference, tmp_path)
    assert report.passed, report
    assert all(result.doc for result in report.results), "every check needs a docstring"


def test_a_starter_failure_names_the_placeholder(tmp_path):
    report = run_with(CONTENT.exercises["py-01"], CONTENT.exercises["py-01"].starter, tmp_path)
    assert any("NotImplementedError" in result.message for result in report.results)


def test_a_syntax_error_is_reported_as_a_problem(tmp_path):
    broken = tmp_path / "broken.py"
    broken.write_text("def acres_to_square_feet(acres)\n    return acres\n", encoding="utf-8")
    report = run_with(CONTENT.exercises["py-01"], broken, tmp_path)
    assert not report.passed
    assert "SyntaxError" in report.problem


def test_an_endless_loop_is_stopped(tmp_path):
    endless = tmp_path / "endless.py"
    endless.write_text(
        "def acres_to_square_feet(acres):\n"
        "    while True:\n"
        "        pass\n"
        "def square_feet_to_acres(square_feet):\n"
        "    return 0\n"
        "def parse_number(text):\n"
        "    return 0.0\n",
        encoding="utf-8",
    )
    report = run_with(CONTENT.exercises["py-01"], endless, tmp_path, timeout=8)
    assert "still running" in report.problem


def test_prepare_keeps_your_work_until_you_ask_for_a_fresh_start():
    exercise = CONTENT.exercises["py-01"]
    target = practice.prepare(exercise)
    target.write_text("# my work\n", encoding="utf-8")
    assert practice.prepare(exercise).read_text(encoding="utf-8") == "# my work\n"
    fresh = practice.prepare(exercise, fresh=True)
    assert fresh.read_text(encoding="utf-8") == exercise.starter.read_text(encoding="utf-8")
    assert (fresh.parent / exercise.test_name).exists()


def test_exercises_follow_the_lessons():
    assert [exercise.id for exercise in practice.ordered(CONTENT)] == [
        *(f"py-{number:02d}" for number in range(1, 13)),
        "cc-05",
        "cc-08",
        "cc-09",
        "cc-10",
        "oss-01",
        "oss-02",
        *(f"oss-{number:02d}" for number in range(5, 11)),
        *(f"pair-{number:02d}" for number in range(1, 7)),
        "gis-01",
        "gis-02",
        "gis-03",
    ]
    assert practice.next_exercise(CONTENT, {"py-01"}).id == "py-02"
    assert practice.find(CONTENT, "3").id == "py-03"
    assert practice.find(CONTENT, "spreadsheets") is None
    assert practice.find(CONTENT, "tidy").id == "py-02"
