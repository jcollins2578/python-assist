from __future__ import annotations

from python_assist import lessons, notebooks, progress
from python_assist.content import packaged

CONTENT = packaged()


def test_the_path_starts_at_setup_01():
    assert lessons.next_lesson(CONTENT, set()).id == "setup-01"


def test_finishing_a_lesson_moves_you_on():
    progress.mark_done("setup-01")
    assert "setup-01" in progress.done_lessons()
    assert lessons.next_lesson(CONTENT, progress.done_lessons()).id == "setup-02"
    progress.mark_not_done("setup-01")
    assert "setup-01" not in progress.done_lessons()


def test_lessons_can_be_found_by_id_number_or_title():
    assert lessons.find(CONTENT, "setup-03").id == "setup-03"
    assert lessons.find(CONTENT, "2").id == "setup-02"
    assert lessons.find(CONTENT, "git").id == "setup-03"
    assert lessons.find(CONTENT, "no such lesson") is None


def test_notebooks_are_found_by_id_or_title():
    assert notebooks.find("lists", CONTENT.notebooks).id == "lists"
    assert notebooks.find("Functions", CONTENT.notebooks).id == "functions"
    assert notebooks.find("comp", CONTENT.notebooks).id == "comprehensions"


def test_your_copy_keeps_your_edits_until_you_ask_for_a_fresh_one():
    notebook = notebooks.find("lists", CONTENT.notebooks)
    copy = notebooks.workspace_copy(notebook)
    copy.write_text("# my edits\n", encoding="utf-8")
    assert notebooks.workspace_copy(notebook).read_text(encoding="utf-8") == "# my edits\n"
    fresh = notebooks.workspace_copy(notebook, fresh=True)
    assert fresh.read_text(encoding="utf-8") == notebook.path.read_text(encoding="utf-8")


def test_marimo_options_come_before_the_file_name():
    command = notebooks.marimo_command(CONTENT.notebooks[0].path, headless=True, port=2799)
    assert command[-1].endswith(".py")
    assert {"--headless", "--port", "2799", "--no-sandbox"} <= set(command[:-1])


def test_course_notebooks_run_when_they_open():
    command = notebooks.marimo_command(CONTENT.notebooks[0].path)
    position = command.index("--config")
    assert command[position + 1] == "runtime.auto_instantiate=true"
