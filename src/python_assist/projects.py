"""``pyassist new``: a new uv project, ready from the first commit to be an open-source project."""

from __future__ import annotations

import re
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

from python_assist import patterns
from python_assist.paths import content_dir

NAME = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
KIT_PATTERNS = ("license", "ci", "tests")
KIT_TEMPLATES = ("README.md", "CLAUDE.md", "CHANGELOG.md", ".gitattributes")
DEV_TOOLS = ("pytest", "ruff")
# Tool caches, and .env: the file that holds real keys and passwords stays off GitHub.
GITIGNORE_EXTRA = (".pytest_cache/", ".ruff_cache/", ".env")

Announce = Callable[[str], None]
Run = Callable[[list[str], Path], int]


class ProjectError(RuntimeError):
    """The project could not be created; the message says why."""


def check_name(name: str) -> None:
    if not NAME.fullmatch(name):
        raise ProjectError(
            f"{name!r} is not a usable project name. Use lowercase letters, digits and "
            "single hyphens, starting with a letter: parcel-tools"
        )


def _git_identity(folder: Path) -> bool:
    git = shutil.which("git")
    if git is None:
        return False
    for key in ("user.name", "user.email"):
        done = subprocess.run(
            [git, "config", key], cwd=folder, capture_output=True, text=True, check=False
        )
        if done.returncode != 0 or not done.stdout.strip():
            return False
    return True


def create(
    name: str,
    parent: Path,
    python: str,
    description: str,
    announce: Announce,
    run: Run,
    warn: Announce | None = None,
) -> Path:
    """Create the project and return its folder.

    ``announce`` reports each file added, ``warn`` anything you still need to do, and ``run``
    runs one command in a folder and returns its exit code, so the caller decides how commands
    are shown.
    """
    warn = warn or announce
    check_name(name)
    parent = parent.resolve()
    root = parent / name
    if root.exists() and any(root.iterdir()):
        raise ProjectError(f"{root} already exists and is not empty.")
    uv = shutil.which("uv")
    if uv is None:
        raise ProjectError("uv is not on PATH. Install it first: https://docs.astral.sh/uv/")
    parent.mkdir(parents=True, exist_ok=True)

    init = [
        uv,
        "init",
        "--package",
        "--name",
        name,
        "--python",
        python,
        "--vcs",
        "git",
        "--no-readme",
        "--author-from",
        "none",
        "--description",
        description,
        str(root),
    ]
    if run(init, parent) != 0:
        raise ProjectError("uv init did not finish; its message is above.")

    project = patterns.find_project(root)
    values = {**project.values(), "description": description}
    templates = content_dir() / "templates" / "project"
    for file_name in KIT_TEMPLATES:
        text = patterns.render(
            (templates / f"{file_name}.tmpl").read_text(encoding="utf-8"), values
        )
        (root / file_name).write_text(text, encoding="utf-8", newline="\n")
        announce(file_name)
    every = patterns.load_all()
    for pattern_id in KIT_PATTERNS:
        for path in patterns.write(patterns.plan(every[pattern_id], project, values)):
            announce(path.relative_to(root).as_posix())

    gitignore = root / ".gitignore"
    lines = gitignore.read_text(encoding="utf-8").splitlines() if gitignore.exists() else []
    missing = [line for line in GITIGNORE_EXTRA if line not in lines]
    if missing:
        gitignore.write_text("\n".join([*lines, *missing]) + "\n", encoding="utf-8", newline="\n")
        announce(".gitignore (tool caches and .env added)")

    if run([uv, "add", "--dev", *DEV_TOOLS], root) != 0:
        warn("uv add did not finish; run `uv add --dev pytest ruff` once you are online")
    run([uv, "run", "pytest", "-q"], root)

    git = shutil.which("git")
    if git and _git_identity(root):
        run([git, "add", "-A"], root)
        run([git, "commit", "-q", "-m", f"Start {name} with Python Assist"], root)
    else:
        warn(
            "No commit yet: git does not know your name and email. Set them for this project "
            '(git config user.name "Your Name" and git config user.email "you@example.com"), '
            'then: git add -A; git commit -m "First commit"'
        )
    return root
