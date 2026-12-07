from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from typer.testing import CliRunner

from python_assist import __version__, practice
from python_assist.cli import app
from python_assist.content import packaged

ROOT = Path(__file__).resolve().parents[1]
runner = CliRunner()


def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output


def test_gate_how_finds_continue_resume_and_slash_resume():
    result = runner.invoke(app, ["how", "pick up where I left off"])
    assert result.exit_code == 0, result.output
    for text in ("claude -c", "claude -r", "/resume"):
        assert text in result.output


def test_how_explains_nothing_found():
    result = runner.invoke(app, ["how", "zzzz", "qqqq"])
    assert result.exit_code == 0
    assert "Nothing matches" in result.output


def test_learn_shows_the_first_lesson_then_moves_on():
    first = runner.invoke(app, ["learn"])
    assert first.exit_code == 0, first.output
    assert "setup-01" in first.output
    done = runner.invoke(app, ["learn", "--done"])
    assert "Marked setup-01 as finished" in done.output
    listing = runner.invoke(app, ["learn", "--list"])
    assert "done" in listing.output and "setup-04" in listing.output


def test_learn_unknown_lesson_fails_politely():
    result = runner.invoke(app, ["learn", "setup-99"])
    assert result.exit_code == 1
    assert "No lesson matches" in result.output


def test_explore_lists_and_copies_notebooks():
    listing = runner.invoke(app, ["explore"])
    assert listing.exit_code == 0
    assert "comprehensions" in listing.output
    result = runner.invoke(app, ["explore", "lists", "--path"])
    assert result.exit_code == 0, result.output
    assert Path(result.output.strip()).exists()


def test_doctor_passes_on_this_repository():
    result = runner.invoke(app, ["doctor", str(ROOT), "--no-machine"])
    assert result.exit_code == 0, result.output
    assert "Project checks pass" in result.output


def test_gate_practice_check_pass_and_progress_survives_a_restart():
    started = runner.invoke(app, ["practice", "py-01"])
    assert started.exit_code == 0, started.output
    assert "units.py" in started.output

    first = runner.invoke(app, ["check"])
    assert first.exit_code == 1, first.output
    assert "fail" in first.output
    assert "placeholder" in first.output

    exercise = packaged().exercises["py-01"]
    shutil.copyfile(exercise.reference, practice.exercise_folder(exercise) / exercise.module)
    second = runner.invoke(app, ["check"])
    assert second.exit_code == 0, second.output
    assert "All 6 checks pass" in second.output

    # A brand-new process reads the same progress from disk.
    restarted = subprocess.run(
        [sys.executable, "-m", "python_assist", "status"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "COLUMNS": "120"},
        check=False,
    )
    assert restarted.returncode == 0, restarted.stderr
    assert "1 of 33 passed" in restarted.stdout


def test_hints_come_one_at_a_time():
    runner.invoke(app, ["practice", "py-02"])
    first = runner.invoke(app, ["hint"])
    assert "Hint 1 of 3" in first.output
    second = runner.invoke(app, ["hint"])
    assert "Hint 2 of 3" in second.output
    runner.invoke(app, ["hint"])
    every = runner.invoke(app, ["hint"])
    assert "seen all 3 hints" in every.output


def test_practice_moves_on_after_a_pass():
    exercise = packaged().exercises["py-01"]
    runner.invoke(app, ["practice", "py-01"])
    shutil.copyfile(exercise.reference, practice.exercise_folder(exercise) / exercise.module)
    runner.invoke(app, ["check"])
    following = runner.invoke(app, ["practice"])
    assert "py-02" in following.output


def test_try_explains_an_error(tmp_path):
    script = tmp_path / "oops.py"
    script.write_text("print(total)\n", encoding="utf-8")
    result = runner.invoke(app, ["try", str(script)])
    assert result.exit_code == 1
    assert "NameError" in result.output
    assert "before anything was assigned" in result.output


def test_cards_export(tmp_path):
    out = tmp_path / "deck.apkg"
    result = runner.invoke(app, ["cards", "--out", str(out)])
    assert result.exit_code == 0, result.output
    assert out.exists()


def test_status_shows_progress():
    result = runner.invoke(app, ["status"])
    assert result.exit_code == 0
    assert "Lessons" in result.output and "Exercises" in result.output
