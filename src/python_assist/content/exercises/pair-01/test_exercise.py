"""Checks for exercise pair-01. Each docstring says, in plain words, what is expected."""

import inspect

from plan import next_task, progress, tasks

PLAN = """# Plan: a --hectares option

Some text that is not a task.

- [x] Read how the report prints areas
- [x] Write a failing test for hectares
- [ ] Add the option to the parser
  - [X] Choose the option's name
  * [ ] Convert in one place only
- [ ]   Update the README
- [] not a task: no space inside the brackets
"""


def test_tasks_is_a_generator():
    """tasks gives a generator, which hands out the tasks one at a time."""
    assert inspect.isgenerator(tasks(PLAN))


def test_tasks_in_order():
    """tasks yields (done, text) for the six tasks, in order, with tidy text."""
    assert list(tasks(PLAN)) == [
        (True, "Read how the report prints areas"),
        (True, "Write a failing test for hectares"),
        (False, "Add the option to the parser"),
        (True, "Choose the option's name"),
        (False, "Convert in one place only"),
        (False, "Update the README"),
    ]


def test_progress():
    """progress gives (3, 6): three of the six tasks are done."""
    assert progress(PLAN) == (3, 6)


def test_next_task():
    """next_task gives "Add the option to the parser", the first one not done."""
    assert next_task(PLAN) == "Add the option to the parser"


def test_everything_done():
    """When every task is done, next_task gives None, and a plan with no tasks is (0, 0)."""
    assert next_task("- [x] One\n- [x] Two\n") is None
    assert progress("Just notes.") == (0, 0)
