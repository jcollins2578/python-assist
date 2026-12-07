"""Exercise oss-02: read a project's pyproject.toml. A reference solution."""

import tomllib
from pathlib import Path


def package_name(requirement: str) -> str:
    """The package in a requirement such as "rich>=15" or "typer[all]>=0.29,<1"."""
    for index, character in enumerate(requirement):
        if character in " [<>=!~;":
            return requirement[:index]
    return requirement


def read_project(path: Path) -> dict:
    """The name, version, python, dependencies and commands of a pyproject.toml file."""
    with path.open("rb") as handle:
        project = tomllib.load(handle)["project"]
    return {
        "name": project["name"],
        "version": project["version"],
        "python": project.get("requires-python", ""),
        "dependencies": [package_name(item) for item in project.get("dependencies", [])],
        "commands": list(project.get("scripts", {})),
    }


def python_at_least(requires: str) -> tuple[int, ...]:
    """The lowest Python a requires-python such as ">=3.12" allows, as (3, 12)."""
    if not requires.startswith(">="):
        raise ValueError(f"expected a lower bound such as >=3.12, not {requires!r}")
    return tuple(int(part) for part in requires.removeprefix(">=").strip().split("."))
