"""Open concept notebooks in marimo, from your own editable copy."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from python_assist.content import Notebook
from python_assist.paths import workspace


def find(name: str, notebooks: tuple[Notebook, ...]) -> Notebook | None:
    """A notebook by id ("lists"), by title, or by the start of either."""
    key = name.strip().lower()
    for notebook in notebooks:
        if key in (notebook.id, notebook.title.lower()):
            return notebook
    for notebook in notebooks:
        if notebook.id.startswith(key) or notebook.title.lower().startswith(key):
            return notebook
    return next((n for n in notebooks if key in n.title.lower()), None)


def workspace_copy(notebook: Notebook, fresh: bool = False) -> Path:
    """Your copy of a notebook, made on first use so your edits never touch the original.

    With ``fresh=True`` the copy is replaced by the original.
    """
    target = workspace() / "notebooks" / notebook.path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    if fresh or not target.exists():
        shutil.copyfile(notebook.path, target)
    return target


def marimo_command(path: Path, headless: bool = False, port: int | None = None) -> list[str]:
    """The command that opens a notebook in marimo's editor.

    The course notebooks run as soon as they open (marimo's own default since 0.26 is to
    wait for you to press Run). Options go before the file name: marimo passes anything
    after it to the notebook.
    """
    command = [
        sys.executable,
        "-m",
        "marimo",
        "edit",
        "--config",
        "runtime.auto_instantiate=true",
        "--no-sandbox",
        "--skip-update-check",
    ]
    if headless:
        command.append("--headless")
    if port:
        command += ["--port", str(port)]
    command.append(str(path))
    return command


def launch(path: Path, headless: bool = False, port: int | None = None) -> int:
    """Run marimo until you stop it with Ctrl+C; returns its exit code."""
    try:
        return subprocess.call(marimo_command(path, headless, port))
    except KeyboardInterrupt:
        return 0
