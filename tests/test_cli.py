from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from python_assist import __version__
from python_assist.cli import app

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
