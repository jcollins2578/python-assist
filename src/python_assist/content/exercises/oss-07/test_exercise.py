"""Checks for exercise oss-07. Each docstring says, in plain words, what is expected."""

from pathlib import Path

from workflow import job_names, load, run_commands, triggers

HERE = Path(__file__).parent


def example() -> dict:
    return load(HERE / "example-ci.yml")


def test_load_gives_a_dictionary():
    """load reads example-ci.yml into a dictionary whose name is "CI"."""
    workflow = example()
    assert isinstance(workflow, dict)
    assert workflow["name"] == "CI"


def test_triggers_despite_the_on_trap():
    """triggers gives ["push", "pull_request"], even though YAML reads on as True."""
    assert triggers(example()) == ["push", "pull_request"]


def test_triggers_of_a_single_event():
    """A workflow with on: push gives ["push"]."""
    assert triggers({True: "push", "jobs": {}}) == ["push"]


def test_job_names_in_order():
    """job_names gives ["test", "build"]."""
    assert job_names(example()) == ["test", "build"]


def test_run_commands_skip_actions():
    """run_commands for "test" gives the three uv commands, skipping the uses: steps."""
    assert run_commands(example(), "test") == [
        "uv sync --locked",
        "uv run ruff check .",
        "uv run pytest",
    ]


def test_run_commands_of_another_job():
    """run_commands for "build" gives ["uv build"]."""
    assert run_commands(example(), "build") == ["uv build"]
