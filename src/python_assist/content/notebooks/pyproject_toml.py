import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # pyproject.toml

    `pyproject.toml` is the one file that describes a Python project: its name and version,
    the Python it needs, the packages it depends on, the commands it installs, and settings
    for tools such as ruff and pytest. It is written in TOML, and the standard library's
    `tomllib` reads it. Edit the example and the table below updates.
    """)
    return


@app.cell
def _(mo):
    source = mo.ui.code_editor(
        value="""[project]
name = "parcel-tools"
version = "0.3.0"
description = "Convert and report on land parcels."
requires-python = ">=3.12"
dependencies = [
    "rich>=15",
    "typer>=0.29,<1",
]

[project.scripts]
parcel-tools = "parcel_tools:main"

[dependency-groups]
dev = ["pytest>=9.2", "ruff>=0.17"]

[build-system]
requires = ["uv_build>=0.11,<0.12"]
build-backend = "uv_build"

[tool.ruff]
line-length = 100
""",
        language="toml",
        label="pyproject.toml",
    )
    source
    return (source,)


@app.cell
def _(mo, source):
    import re
    import tomllib

    def package_name(requirement: str) -> str:
        """The package in a requirement such as "typer>=0.29,<1": the part before the version."""
        return re.split(r"[\s\[<>=!~;]", requirement, maxsplit=1)[0]

    try:
        project = tomllib.loads(source.value)
        _info = project.get("project", {})
        _rows = [
            ("name", _info.get("name")),
            ("version", _info.get("version")),
            ("requires-python", _info.get("requires-python")),
            ("dependencies", ", ".join(map(package_name, _info.get("dependencies", [])))),
            ("commands it installs", ", ".join(_info.get("scripts", {}))),
            (
                "dev tools",
                ", ".join(map(package_name, project.get("dependency-groups", {}).get("dev", []))),
            ),
            ("tools with settings", ", ".join(project.get("tool", {}))),
        ]
        _shown = mo.md(
            "\n".join(
                ["| Key | Value |", "| --- | --- |"] + [f"| {_k} | `{_v}` |" for _k, _v in _rows]
            )
        )
    except tomllib.TOMLDecodeError as _error:
        project = {}
        _shown = mo.callout(mo.md(f"That is not valid TOML: `{_error}`"), kind="warn")
    _shown
    return package_name, project, re, tomllib


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Reading the file

    - `[project]` is the standard table every packaging tool understands.
    - Each dependency is a name and a version range: `rich>=15` means version 15 or later;
      `typer>=0.29,<1` also rules out version 1, which might break things.
    - `[project.scripts]` maps a command name to a function, `package:function`. Installing
      the project creates that command.
    - `[dependency-groups]` lists tools you need only while developing, such as pytest.
    - `[build-system]` says how to turn the project into a package others can install.
    - Every `[tool.<name>]` table holds one tool's settings.

    ## Try this

    1. Add `"openpyxl>=3.1"` to `dependencies` and watch the table.
    2. Break the TOML on purpose, such as a missing closing quote, and read the error.

    In a real project, let uv edit the file: `uv add openpyxl` adds the line and updates
    `uv.lock` and the environment together.
    """)
    return


@app.cell
def _(mo, package_name, project):
    _names = [package_name(_r) for _r in project.get("project", {}).get("dependencies", [])]
    if "openpyxl" in _names:
        _message = mo.callout(mo.md("Right: openpyxl is a dependency now."), kind="success")
    else:
        _message = mo.callout(mo.md("Add openpyxl to `dependencies` for task 1."), kind="info")
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Change `version` with `uv version --bump minor` (or `patch`, `major`), and record the
      change in `CHANGELOG.md`.
    - Prefer lower bounds (`>=`) for dependencies, and let `uv.lock` pin exact versions.
    - Commit both `pyproject.toml` and `uv.lock`.
    """)
    return


if __name__ == "__main__":
    app.run()
