"""Release checks: one version everywhere, the files a public repository needs, a full wheel."""

from __future__ import annotations

import re
import shutil
import subprocess
import tomllib
import zipfile
from pathlib import Path

import pytest

from python_assist import __version__

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "src" / "python_assist"
COMMUNITY_FILES = (
    "README.md",
    "LICENSE",
    "src/python_assist/content/LICENSE.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/content_correction.md",
    ".github/ISSUE_TEMPLATE/idea.md",
)


def project() -> dict:
    with (ROOT / "pyproject.toml").open("rb") as handle:
        return tomllib.load(handle)["project"]


def test_the_version_has_three_numbers():
    assert re.fullmatch(r"\d+\.\d+\.\d+", project()["version"])


def test_the_installed_version_matches_pyproject():
    assert __version__ == project()["version"]


def test_the_changelog_has_a_section_for_this_version():
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    heading = rf"^## {re.escape(project()['version'])} \(\d{{4}}-\d{{2}}-\d{{2}}\)$"
    assert re.search(heading, changelog, re.MULTILINE), "Add a dated section for this version"


@pytest.mark.parametrize("name", COMMUNITY_FILES)
def test_the_repository_has_its_community_files(name):
    path = ROOT / name
    assert path.is_file(), f"{name} is missing"
    assert path.read_text(encoding="utf-8").strip()


def test_issue_templates_have_front_matter():
    for path in (ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert text.startswith("---\n"), path.name
        front = text.split("---\n", 2)[1]
        assert re.search(r"^name: \S", front, re.MULTILINE), path.name
        assert re.search(r"^about: \S", front, re.MULTILINE), path.name


def test_no_placeholders_left_in_the_public_files():
    for name in (*COMMUNITY_FILES, "pyproject.toml"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "<repository URL>" not in text, name
        assert "TODO" not in text, name


def test_project_links_point_at_the_repository():
    urls = project()["urls"]
    repository = urls["Repository"]
    assert re.fullmatch(r"https://github\.com/[\w.-]+/python-assist", repository)
    for name, url in urls.items():
        assert url.startswith(repository), name
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"git+{repository}" in readme
    assert f"git clone {repository}" in readme


@pytest.mark.slow
@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv on PATH")
def test_the_wheel_contains_every_package_file(tmp_path):
    """A plain uv tool install gets only what the wheel holds: every lesson, notebook, etc."""
    done = subprocess.run(
        [shutil.which("uv"), "build", "--wheel", "--out-dir", str(tmp_path)],
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=600,
        check=False,
    )
    assert done.returncode == 0, done.stdout[-2000:] + done.stderr[-2000:]
    wheel = next(tmp_path.glob("*.whl"))
    with zipfile.ZipFile(wheel) as archive:
        packed = {name for name in archive.namelist() if not name.endswith("/")}
    expected = {
        path.relative_to(PACKAGE.parent).as_posix()
        for path in PACKAGE.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    assert expected - packed == set()
    assert any(name.endswith(".dist-info/licenses/LICENSE") for name in packed)
