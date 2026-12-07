"""Exercise oss-07: read a CI workflow.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

from pathlib import Path

import yaml


def load(path: Path) -> dict:
    """The workflow in a YAML file, as a dictionary."""
    raise NotImplementedError("Write load")


def triggers(workflow: dict) -> list[str]:
    """The names of the events that start the workflow."""
    raise NotImplementedError("Write triggers")


def job_names(workflow: dict) -> list[str]:
    """The names of the jobs, in order."""
    raise NotImplementedError("Write job_names")


def run_commands(workflow: dict, job: str) -> list[str]:
    """The run command of each step in a job, skipping steps that use an action."""
    raise NotImplementedError("Write run_commands")
