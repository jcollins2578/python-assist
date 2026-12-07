from __future__ import annotations

import re
import subprocess
import sys

import pytest

from python_assist.content import packaged

CONTENT = packaged()


def run(command: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        check=False,
        **kwargs,
    )


def test_about_eighty_command_entries_or_more():
    assert len(CONTENT.commands) >= 80


def test_claude_code_entries_record_the_version_they_were_checked_against():
    for command in CONTENT.commands:
        if command.tool == "claude-code":
            assert re.fullmatch(r"\d+\.\d+\.\d+", command.checked), command.id


def test_every_source_is_an_https_link():
    for command in CONTENT.commands:
        assert command.source.startswith("https://"), command.id


def test_examples_work_in_windows_powershell():
    for command in CONTENT.commands:
        assert "&&" not in command.example, command.id
        assert not command.example.startswith(("export ", "source ", "sudo ")), command.id


def test_track_zero_has_four_lessons():
    setup = next(track for track in CONTENT.tracks if track.number == 0)
    assert len(setup.lessons) == 4


def test_forty_one_concept_notebooks_or_more():
    assert len(CONTENT.notebooks) >= 41


def test_thirty_exercises_and_120_command_entries():
    assert len(CONTENT.exercises) >= 33
    assert len(CONTENT.commands) >= 120


def test_no_notebook_file_hides_a_real_module():
    """Workspace copies sit side by side, so a dataclasses.py would hide the real module."""
    import importlib.util

    for notebook in CONTENT.notebooks:
        assert importlib.util.find_spec(notebook.path.stem) is None, notebook.path.name


def test_track_one_has_twelve_lessons_with_exercises():
    python = next(track for track in CONTENT.tracks if track.number == 1)
    assert len(python.lessons) == 12
    for lesson_id in python.lessons:
        lesson = CONTENT.lessons[lesson_id]
        assert lesson.exercise, lesson_id
        assert lesson.notebooks, lesson_id


def test_track_two_has_ten_lessons():
    claude_code = next(track for track in CONTENT.tracks if track.number == 2)
    assert len(claude_code.lessons) == 10


def test_track_three_has_ten_lessons():
    open_source = next(track for track in CONTENT.tracks if track.number == 3)
    assert len(open_source.lessons) == 10


def test_the_gis_pack_has_five_lessons():
    gis = next(track for track in CONTENT.tracks if track.id == "gis")
    assert gis.number == 5
    assert len(gis.lessons) == 5
    assert all(CONTENT.lessons[f"gis-0{number}"].exercise for number in (1, 2, 3))


def test_track_four_has_six_lessons_with_exercises():
    together = next(track for track in CONTENT.tracks if track.number == 4)
    assert len(together.lessons) == 6
    assert all(CONTENT.lessons[lesson_id].exercise for lesson_id in together.lessons)


def test_no_example_passes_a_bare_empty_argument():
    """Windows PowerShell 5.1 drops "" before a program sees it; write '""' instead."""
    for command in CONTENT.commands:
        assert not re.search(r'(^|\s)""(\s|$)', command.example), command.id


def test_every_exercise_has_at_least_two_hints():
    for exercise in CONTENT.exercises.values():
        assert len(exercise.hints) >= 2, exercise.id


def test_review_cards_cover_every_track():
    tracks = {deck.track for deck in CONTENT.decks}
    assert {track.id for track in CONTENT.tracks} <= tracks
    assert sum(len(deck.cards) for deck in CONTENT.decks) >= 105


@pytest.mark.parametrize("notebook", CONTENT.notebooks, ids=lambda notebook: notebook.id)
def test_notebook_runs_as_a_script(notebook, tmp_path):
    result = run([sys.executable, str(notebook.path)], cwd=tmp_path)
    assert result.returncode == 0, result.stderr[-3000:]


def test_notebooks_pass_marimo_check():
    paths = [str(notebook.path) for notebook in CONTENT.notebooks]
    result = run([sys.executable, "-m", "marimo", "check", *paths])
    assert result.returncode == 0, (result.stdout + result.stderr)[-4000:]
