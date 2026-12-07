"""Exercise oss-07: read a CI workflow. A reference solution."""

from pathlib import Path

import yaml


def load(path: Path) -> dict:
    """The workflow in a YAML file, as a dictionary."""
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def triggers(workflow: dict) -> list[str]:
    """The names of the events that start the workflow."""
    events = workflow.get("on", workflow.get(True))
    if isinstance(events, str):
        return [events]
    return list(events or [])


def job_names(workflow: dict) -> list[str]:
    """The names of the jobs, in order."""
    return list(workflow.get("jobs", {}))


def run_commands(workflow: dict, job: str) -> list[str]:
    """The run command of each step in a job, skipping steps that use an action."""
    return [step["run"] for step in workflow["jobs"][job]["steps"] if "run" in step]
