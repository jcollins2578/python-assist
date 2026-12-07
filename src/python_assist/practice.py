"""Exercises: your own copy to edit, checks that run your code, and results in plain words."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from python_assist.content import Content, Exercise
from python_assist.paths import workspace

REPORT_NAME = ".pyassist-check.json"
# An empty pytest.ini stops pytest from picking up settings from folders above yours.
PYTEST_INI = "[pytest]\n"


@dataclass(frozen=True)
class CheckResult:
    """One check and how it went: ``passed``, ``failed`` or ``error``."""

    name: str
    doc: str
    outcome: str
    message: str = ""


@dataclass(frozen=True)
class CheckReport:
    """All the checks from one run, or the problem that stopped them running."""

    results: tuple[CheckResult, ...] = ()
    problem: str = ""

    @property
    def passed_count(self) -> int:
        return sum(result.outcome == "passed" for result in self.results)

    @property
    def total(self) -> int:
        return len(self.results)

    @property
    def passed(self) -> bool:
        return not self.problem and self.total > 0 and self.passed_count == self.total


def exercise_folder(exercise: Exercise) -> Path:
    """Where your copy of an exercise lives."""
    return workspace() / "exercises" / exercise.id


def prepare(exercise: Exercise, fresh: bool = False) -> Path:
    """Make your copy of an exercise and return the file you edit.

    Your file is copied from the starter once and never overwritten, unless ``fresh`` is
    set. The checks, their support files and pytest settings are refreshed each time: they
    belong to the course.
    """
    folder = exercise_folder(exercise)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / exercise.module
    if fresh or not target.exists():
        shutil.copyfile(exercise.starter, target)
    shutil.copyfile(exercise.tests, folder / exercise.test_name)
    for name in exercise.support:
        shutil.copyfile(exercise.folder / name, folder / name)
    (folder / "pytest.ini").write_text(PYTEST_INI, encoding="utf-8")
    return target


def run_checks(folder: Path, test_file: Path, timeout: float = 60) -> CheckReport:
    """Run one exercise's checks in a separate Python process and collect the results."""
    report_path = folder / REPORT_NAME
    report_path.unlink(missing_ok=True)
    env = {
        **os.environ,
        "PYASSIST_CHECK_REPORT": str(report_path),
        "PYTHONUTF8": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "-p",
        "no:cacheprovider",
        "-p",
        "python_assist.check_plugin",
        str(test_file),
    ]
    try:
        completed = subprocess.run(
            command,
            cwd=folder,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return CheckReport(
            problem=f"The checks were still running after {timeout:.0f} seconds, so they were "
            "stopped. Look for a loop that never ends."
        )
    if not report_path.exists():
        tail = (completed.stdout + completed.stderr).strip().splitlines()[-15:]
        return CheckReport(problem="The checks could not run:\n" + "\n".join(tail))
    data = json.loads(report_path.read_text(encoding="utf-8"))
    report_path.unlink(missing_ok=True)
    results: list[CheckResult] = []
    problem = ""
    for item in data.get("results", []):
        if item["kind"] == "collect":
            problem = item["message"]
            continue
        results.append(
            CheckResult(
                name=item["name"],
                doc=item["doc"],
                outcome=item["outcome"],
                message=item["message"],
            )
        )
    return CheckReport(results=tuple(results), problem=problem)


def report_text(report: CheckReport, lines_per_failure: int = 12) -> str:
    """The results in plain text, to send along with a question."""
    if report.problem:
        if report.problem.startswith("The checks"):
            return report.problem
        return "The checks could not run:\n" + report.problem
    lines = [f"{report.passed_count} of {report.total} checks pass."]
    for result in report.results:
        lines.append(f"- {result.outcome}: {result.doc or result.name}")
        if result.outcome != "passed":
            lines += [f"    {line}" for line in result.message.splitlines()[:lines_per_failure]]
    return "\n".join(lines)


def check(exercise: Exercise, timeout: float = 60) -> CheckReport:
    """Run the checks on your copy of an exercise, making the copy first if needed."""
    prepare(exercise)
    folder = exercise_folder(exercise)
    return run_checks(folder, folder / exercise.test_name, timeout)


def ordered(content: Content) -> list[Exercise]:
    """Every exercise, in the order of the lessons that hold them."""
    return [
        content.exercises[lesson.exercise] for lesson in content.lessons.values() if lesson.exercise
    ]


def next_exercise(content: Content, passed: set[str]) -> Exercise | None:
    """The first exercise you have not passed, or None when all are done."""
    return next((e for e in ordered(content) if e.id not in passed), None)


def find(content: Content, name: str) -> Exercise | None:
    """An exercise by id ("py-02"), by number ("2"), or by words in its title."""
    key = name.strip().lower()
    if key in content.exercises:
        return content.exercises[key]
    every = ordered(content)
    if key.isdigit() and 1 <= int(key) <= len(every):
        return every[int(key) - 1]
    return next((e for e in every if key in e.title.lower()), None)
