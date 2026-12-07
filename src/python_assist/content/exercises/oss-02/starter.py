"""Exercise oss-02: read a project's pyproject.toml.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import tomllib
from pathlib import Path


def package_name(requirement: str) -> str:
    """The package in a requirement such as "rich>=15" or "typer[all]>=0.29,<1"."""
    raise NotImplementedError("Write package_name")


def read_project(path: Path) -> dict:
    """The name, version, python, dependencies and commands of a pyproject.toml file."""
    raise NotImplementedError("Write read_project")


def python_at_least(requires: str) -> tuple[int, ...]:
    """The lowest Python a requires-python such as ">=3.12" allows, as (3, 12)."""
    raise NotImplementedError("Write python_at_least")
