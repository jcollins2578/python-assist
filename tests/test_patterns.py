from __future__ import annotations

import os
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from python_assist import doctor, patterns, projects
from python_assist.cli import app

runner = CliRunner()
CODE_PATTERNS = (
    "tests",
    "logging",
    "settings",
    "cli",
    "sqlite",
    "http",
    "spreadsheets",
    "changelog",
    "packaging",
    "qgis-plugin",
)
ALL_PATTERNS = {*CODE_PATTERNS, "license", "ci", "readme"}


def make_project(root: Path, name: str = "demo-app") -> Path:
    """A minimal src-layout project, like the one uv init --package makes."""
    package = name.replace("-", "_")
    (root / "src" / package).mkdir(parents=True)
    (root / "src" / package / "__init__.py").write_text(
        'def main() -> None:\n    print("Hello from demo-app!")\n', encoding="utf-8"
    )
    (root / "pyproject.toml").write_text(
        f'[project]\nname = "{name}"\nversion = "0.1.0"\nrequires-python = ">=3.12"\n\n'
        f'[project.scripts]\n{name} = "{package}:main"\n',
        encoding="utf-8",
    )
    return root


def run_pytest(root: Path) -> subprocess.CompletedProcess[str]:
    (root / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": str(root / "src"), "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(root / "tests")],
        cwd=root,
        env=env,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
        check=False,
    )


def test_the_built_in_patterns_load():
    found = patterns.load_all()
    assert set(found) == ALL_PATTERNS
    assert "_skeleton" not in found
    assert all(pattern.builtin for pattern in found.values())


def test_the_readme_kit_gives_github_valid_templates(tmp_path):
    project = patterns.find_project(make_project(tmp_path))
    patterns.write(patterns.plan(patterns.load_all()["readme"], project))
    for name in ("bug_report.md", "feature_request.md"):
        text = (tmp_path / ".github" / "ISSUE_TEMPLATE" / name).read_text(encoding="utf-8")
        _, front, _ = text.split("---", 2)
        meta = yaml.safe_load(front)
        assert meta["name"] and meta["about"], name
        assert "demo-app" in meta["about"]
    assert (tmp_path / ".github" / "pull_request_template.md").exists()
    assert "## Install" in (tmp_path / "README.md").read_text(encoding="utf-8")


def test_the_changelog_starts_at_the_projects_version(tmp_path):
    root = make_project(tmp_path)
    pyproject = root / "pyproject.toml"
    pyproject.write_text(
        pyproject.read_text(encoding="utf-8").replace("0.1.0", "1.4.2"), encoding="utf-8"
    )
    project = patterns.find_project(root)
    patterns.write(patterns.plan(patterns.load_all()["changelog"], project))
    assert "## 1.4.2 (unreleased)" in (root / "CHANGELOG.md").read_text(encoding="utf-8")


def test_every_code_pattern_passes_its_own_tests_and_lint(tmp_path):
    project = patterns.find_project(make_project(tmp_path))
    found = patterns.load_all()
    for pattern_id in CODE_PATTERNS:
        patterns.write(patterns.plan(found[pattern_id], project))
    result = run_pytest(tmp_path)
    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
    # ruff's default rules, as a new project's CI runs them.
    lint = subprocess.run(
        [sys.executable, "-m", "ruff", "check", "--isolated", "."],
        cwd=tmp_path,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert lint.returncode == 0, lint.stdout[-3000:]


def test_the_license_names_the_year_and_an_author(tmp_path):
    project = patterns.find_project(make_project(tmp_path))
    text = patterns.plan(patterns.load_all()["license"], project)[0].text
    assert "MIT License" in text
    assert str(date.today().year) in text
    assert "${" not in text


def test_the_ci_workflow_keeps_githubs_own_placeholders(tmp_path):
    project = patterns.find_project(make_project(tmp_path))
    text = patterns.plan(patterns.load_all()["ci"], project)[0].text
    assert "${{ matrix.os }}" in text
    workflow = yaml.safe_load(text)
    assert workflow["jobs"]["test"]["steps"][-1]["run"] == "uv run pytest"


def test_adding_never_overwrites_a_file(tmp_path):
    project = patterns.find_project(make_project(tmp_path))
    existing = tmp_path / "tests" / "test_log.py"
    existing.parent.mkdir()
    existing.write_text("# mine\n", encoding="utf-8")
    planned = patterns.plan(patterns.load_all()["logging"], project)
    assert [item.exists for item in planned] == [False, True]
    written = patterns.write(planned)
    assert existing.read_text(encoding="utf-8") == "# mine\n"
    assert [path.name for path in written] == ["log.py"]


def test_a_folder_without_a_project_is_refused(tmp_path):
    with pytest.raises(patterns.PatternError, match="pyproject.toml"):
        patterns.find_project(tmp_path)


def test_a_flat_layout_is_explained(tmp_path):
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "flat"\n', encoding="utf-8")
    with pytest.raises(patterns.PatternError, match="src/flat"):
        patterns.find_project(tmp_path)


def test_your_own_pattern_starts_from_a_working_skeleton(tmp_path):
    folder = patterns.scaffold("csv-io")
    assert folder.parent == patterns.user_folder()
    found = patterns.load_all()
    assert not found["csv-io"].builtin
    project = patterns.find_project(make_project(tmp_path / "project"))
    patterns.write(patterns.plan(found["csv-io"], project))
    assert (project.root / "src" / "demo_app" / "csv_io.py").exists()
    result = run_pytest(project.root)
    assert result.returncode == 0, result.stdout[-3000:]
    with pytest.raises(patterns.PatternError):
        patterns.scaffold("csv-io")
    with pytest.raises(patterns.PatternError):
        patterns.scaffold("Bad Name")


def test_add_shows_everything_on_a_dry_run_and_writes_nothing(tmp_path):
    make_project(tmp_path)
    result = runner.invoke(app, ["add", "logging", "--project", str(tmp_path), "--dry-run"])
    assert result.exit_code == 0, result.output
    assert "src/demo_app/log.py" in result.output
    assert "Dry run" in result.output
    assert not (tmp_path / "src" / "demo_app" / "log.py").exists()


def test_add_asks_first_and_writes_nothing_on_no(tmp_path):
    make_project(tmp_path)
    result = runner.invoke(app, ["add", "license", "--project", str(tmp_path)], input="n\n")
    assert "Nothing was written" in result.output
    assert not (tmp_path / "LICENSE").exists()


def test_add_with_yes_writes_the_files(tmp_path):
    make_project(tmp_path)
    result = runner.invoke(app, ["add", "license", "--project", str(tmp_path), "--yes"])
    assert result.exit_code == 0, result.output
    assert (tmp_path / "LICENSE").exists()


def test_patterns_lists_and_starts_your_own():
    listing = runner.invoke(app, ["patterns"])
    assert "logging" in listing.output and "built in" in listing.output
    started = runner.invoke(app, ["patterns", "--new", "sqlite-store"])
    assert started.exit_code == 0, started.output
    assert (patterns.user_folder() / "sqlite-store" / "pattern.toml").exists()


def test_new_rejects_a_bad_name():
    with pytest.raises(projects.ProjectError):
        projects.check_name("My App")
    projects.check_name("parcel-tools")


@pytest.mark.slow
@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv on PATH")
def test_gate_a_new_project_with_patterns_passes_its_tests_and_doctor(tmp_path, monkeypatch):
    monkeypatch.delenv("UV_PYTHON", raising=False)
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    created = runner.invoke(app, ["new", "demo-app", "--path", str(tmp_path), "--python", version])
    assert created.exit_code == 0, created.output
    root = tmp_path / "demo-app"
    for pattern_id in (
        "logging",
        "settings",
        "cli",
        "spreadsheets",
        "changelog",
        "packaging",
        "qgis-plugin",
    ):
        added = runner.invoke(app, ["add", pattern_id, "--project", str(root), "--yes"])
        assert added.exit_code == 0, added.output
    for command in (["run", "pytest", "-q"], ["run", "ruff", "check", "."]):
        done = subprocess.run(
            [shutil.which("uv"), *command],
            cwd=root,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=600,
            check=False,
        )
        assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-2000:]
    assert doctor.fixes(doctor.check_project(root)) == []
