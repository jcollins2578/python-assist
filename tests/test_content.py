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


def test_ten_concept_notebooks():
    assert len(CONTENT.notebooks) == 10


@pytest.mark.parametrize("notebook", CONTENT.notebooks, ids=lambda notebook: notebook.id)
def test_notebook_runs_as_a_script(notebook, tmp_path):
    result = run([sys.executable, str(notebook.path)], cwd=tmp_path)
    assert result.returncode == 0, result.stderr[-3000:]


def test_notebooks_pass_marimo_check():
    paths = [str(notebook.path) for notebook in CONTENT.notebooks]
    result = run([sys.executable, "-m", "marimo", "check", *paths])
    assert result.returncode == 0, (result.stdout + result.stderr)[-4000:]
