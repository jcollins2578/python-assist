"""Code patterns: tested files that ``pyassist add`` drops into a project, never overwriting."""

from __future__ import annotations

import re
import shutil
import string
import subprocess
import tomllib
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from python_assist.paths import content_dir, home

PATTERN_FIELDS = ("id", "title", "summary")
SKELETON = "_skeleton"
PATTERN_ID = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")


class PatternError(ValueError):
    """A pattern is incomplete, or the project does not fit it."""


@dataclass(frozen=True)
class PatternFile:
    """One template and where it goes in a project (``${package}`` and friends allowed)."""

    source: Path
    target: str


@dataclass(frozen=True)
class Pattern:
    """A set of files, the packages they need, and notes on using them."""

    id: str
    title: str
    summary: str
    files: tuple[PatternFile, ...]
    notes: str = ""
    dependencies: tuple[str, ...] = ()
    dev_dependencies: tuple[str, ...] = ()
    lesson: str = ""
    builtin: bool = True


@dataclass(frozen=True)
class Project:
    """A uv project with the src layout, as ``uv init --package`` makes it."""

    root: Path
    name: str
    package: str
    python: str
    version: str = "0.1.0"

    def values(self) -> dict[str, str]:
        """What the ``${...}`` placeholders in templates are filled with."""
        return {
            "name": self.name,
            "package": self.package,
            "python": self.python,
            "version": self.version,
            "year": str(date.today().year),
            "author": _git_author(self.root) or f"The {self.name} contributors",
        }


@dataclass(frozen=True)
class PlannedFile:
    """A file a pattern would write; ``exists`` means one is already there and stays."""

    target: Path
    text: str
    exists: bool


def _git_author(folder: Path) -> str:
    git = shutil.which("git")
    if git is None:
        return ""
    try:
        done = subprocess.run(
            [git, "config", "user.name"],
            cwd=folder,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def builtin_folder() -> Path:
    return content_dir() / "patterns"


def user_folder() -> Path:
    """Your own patterns live here, next to your progress."""
    return home() / "patterns"


def load_pattern(folder: Path, builtin: bool = True) -> Pattern:
    """Read one pattern folder and check that its templates are there."""
    raw = tomllib.loads((folder / "pattern.toml").read_text(encoding="utf-8"))
    missing = [key for key in PATTERN_FIELDS if not raw.get(key)]
    if missing:
        raise PatternError(f"{folder.name}: pattern.toml is missing {', '.join(missing)}")
    if raw["id"] != folder.name:
        raise PatternError(f"{folder.name}: id {raw['id']!r} must match the folder name")
    files: list[PatternFile] = []
    for item in raw.get("file", []):
        source = folder / item["source"]
        if not source.exists():
            raise PatternError(f"{folder.name}: {item['source']} is missing")
        files.append(PatternFile(source=source, target=item["target"]))
    if not files:
        raise PatternError(f"{folder.name}: a pattern needs at least one [[file]]")
    return Pattern(
        id=raw["id"],
        title=raw["title"],
        summary=raw["summary"],
        files=tuple(files),
        notes=raw.get("notes", "").strip(),
        dependencies=tuple(raw.get("dependencies", ())),
        dev_dependencies=tuple(raw.get("dev_dependencies", ())),
        lesson=raw.get("lesson", ""),
        builtin=builtin,
    )


def load_all() -> dict[str, Pattern]:
    """The built-in patterns, then yours. Yours cannot reuse a built-in id."""
    found: dict[str, Pattern] = {}
    for folder, builtin in ((builtin_folder(), True), (user_folder(), False)):
        if not folder.exists():
            continue
        for spec in sorted(folder.glob("*/pattern.toml")):
            if spec.parent.name.startswith("_"):
                continue
            pattern = load_pattern(spec.parent, builtin)
            if pattern.id in found:
                raise PatternError(
                    f"your pattern {pattern.id!r} has the same id as a built-in one; rename it"
                )
            found[pattern.id] = pattern
    return found


def find_project(start: Path) -> Project:
    """The project that holds ``start``: the nearest folder with a pyproject.toml."""
    start = start.resolve()
    root = next((f for f in (start, *start.parents) if (f / "pyproject.toml").exists()), None)
    if root is None:
        raise PatternError(
            f"No pyproject.toml in {start} or the folders above it. "
            "Create a project first: pyassist new <name>"
        )
    data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    project = data.get("project", {})
    name = project.get("name")
    if not name:
        raise PatternError("pyproject.toml has no name under [project]")
    package = re.sub(r"[-.]+", "_", name).lower()
    if not (root / "src" / package / "__init__.py").exists():
        raise PatternError(
            f"Expected the code in src/{package}/__init__.py. pyassist add works with the src "
            "layout that uv init --package and pyassist new create."
        )
    python = project.get("requires-python", ">=3.12").lstrip("<>=~^! ")
    version = str(project.get("version", "0.1.0"))
    return Project(root=root, name=name, package=package, python=python, version=version)


def render(text: str, values: dict[str, str]) -> str:
    """Fill ``${name}``-style placeholders. Anything else, such as GitHub's ``${{ }}``,
    is left exactly as it is."""
    return string.Template(text).safe_substitute(values)


def plan(
    pattern: Pattern, project: Project, extra: dict[str, str] | None = None
) -> list[PlannedFile]:
    """Every file the pattern would write into the project, with its final text."""
    values = {**project.values(), **(extra or {})}
    planned: list[PlannedFile] = []
    for item in pattern.files:
        target = project.root / render(item.target, values)
        text = render(item.source.read_text(encoding="utf-8"), values)
        planned.append(PlannedFile(target=target, text=text, exists=target.exists()))
    return planned


def write(planned: list[PlannedFile]) -> list[Path]:
    """Write the new files. A file that already exists is never touched."""
    written: list[Path] = []
    for item in planned:
        if item.exists or item.target.exists():
            continue
        item.target.parent.mkdir(parents=True, exist_ok=True)
        item.target.write_text(item.text, encoding="utf-8", newline="\n")
        written.append(item.target)
    return written


def dependency_commands(pattern: Pattern) -> list[list[str]]:
    """The uv commands that add the packages a pattern needs."""
    commands: list[list[str]] = []
    if pattern.dependencies:
        commands.append(["uv", "add", *pattern.dependencies])
    if pattern.dev_dependencies:
        commands.append(["uv", "add", "--dev", *pattern.dev_dependencies])
    return commands


def scaffold(pattern_id: str) -> Path:
    """Start your own pattern in your patterns folder, from the built-in skeleton."""
    if not PATTERN_ID.fullmatch(pattern_id):
        raise PatternError("A pattern id uses lowercase letters, digits and hyphens: csv-io")
    if pattern_id in load_all():
        raise PatternError(f"A pattern called {pattern_id!r} already exists.")
    target = user_folder() / pattern_id
    if target.exists():
        raise PatternError(f"{target} already exists.")
    shutil.copytree(builtin_folder() / SKELETON, target)
    module = pattern_id.replace("-", "_")
    for path in [target / "pattern.toml", *target.glob("*.tmpl")]:
        text = path.read_text(encoding="utf-8")
        text = text.replace("PATTERN_MODULE", module).replace("PATTERN_ID", pattern_id)
        path.write_text(text, encoding="utf-8", newline="\n")
    return target
