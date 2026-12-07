"""Checks for exercise oss-02. Each docstring says, in plain words, what is expected."""

from pathlib import Path

import pytest
from project_info import package_name, python_at_least, read_project

HERE = Path(__file__).parent


def test_package_name_drops_the_version():
    """package_name("rich>=15") gives "rich", and "pyyaml" stays "pyyaml"."""
    assert package_name("rich>=15") == "rich"
    assert package_name("pyyaml") == "pyyaml"


def test_package_name_drops_extras_and_ranges():
    """package_name("typer[all]>=0.29,<1") gives "typer"; "ruff ==0.17.6" gives "ruff"."""
    assert package_name("typer[all]>=0.29,<1") == "typer"
    assert package_name("ruff ==0.17.6") == "ruff"


def test_read_the_example_project():
    """read_project reads example-pyproject.toml: name, version, python and package names."""
    info = read_project(HERE / "example-pyproject.toml")
    assert info["name"] == "parcel-tools"
    assert info["version"] == "0.3.0"
    assert info["python"] == ">=3.12"
    assert info["dependencies"] == ["rich", "typer", "openpyxl"]


def test_read_the_commands():
    """read_project lists the commands under [project.scripts], in order."""
    info = read_project(HERE / "example-pyproject.toml")
    assert info["commands"] == ["parcel-tools", "parcel-report"]


def test_a_project_without_lists(tmp_path):
    """A project with no dependencies and no scripts gives empty lists."""
    path = tmp_path / "pyproject.toml"
    path.write_text('[project]\nname = "tiny"\nversion = "0.1.0"\n', encoding="utf-8")
    info = read_project(path)
    assert info["dependencies"] == []
    assert info["commands"] == []


def test_python_at_least():
    """python_at_least(">=3.12") gives (3, 12); "<4" raises ValueError."""
    assert python_at_least(">=3.12") == (3, 12)
    assert python_at_least(">=3.10.4") == (3, 10, 4)
    with pytest.raises(ValueError):
        python_at_least("<4")
