"""Checks for exercise cc-09. Each docstring says, in plain words, what is expected."""

import pytest
from skill_file import command_name, problems, split_front_matter

SKILL = """---
description: Explains a failing pytest test in plain words. Use when a test fails.
disable-model-invocation: true
---

Run `uv run pytest -x -q` and explain the first failure.
Suggest a fix, but do not apply it.
"""


def test_split_front_matter():
    """The front matter is read as YAML, and the body is the instructions, stripped."""
    front_matter, body = split_front_matter(SKILL)
    assert front_matter == {
        "description": "Explains a failing pytest test in plain words. Use when a test fails.",
        "disable-model-invocation": True,
    }
    assert body.startswith("Run `uv run pytest")
    assert body.endswith("do not apply it.")


def test_no_front_matter():
    """Text without a --- line first has no front matter: ({}, the text stripped)."""
    assert split_front_matter("\nJust instructions.\n") == ({}, "Just instructions.")


def test_a_good_skill_has_no_problems():
    """The example skill has no problems."""
    assert problems(SKILL) == []


def test_problems_in_order():
    """Instructions alone are missing the front matter and the description, in that order."""
    found = [problem.lower() for problem in problems("Explain things.")]
    assert len(found) == 2
    assert "front matter" in found[0]
    assert "description" in found[1]


def test_an_empty_description_and_no_instructions():
    """An empty description and no body give a description and an instructions problem."""
    found = [problem.lower() for problem in problems("---\ndescription: ''\nname: x\n---\n")]
    assert len(found) == 2
    assert "description" in found[0]
    assert "instructions" in found[1]


def test_command_name():
    """.claude/skills/explain-failure/SKILL.md runs as /explain-failure."""
    assert command_name(".claude/skills/explain-failure/SKILL.md") == "/explain-failure"


def test_command_name_needs_a_skill_file():
    """A file not named SKILL.md raises ValueError."""
    with pytest.raises(ValueError):
        command_name(".claude/skills/explain-failure/README.md")
