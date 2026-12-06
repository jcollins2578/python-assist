"""Where Python Assist finds its content and keeps your data."""

from __future__ import annotations

import os
from importlib.resources import files
from pathlib import Path


def content_dir() -> Path:
    """The packaged content folder: commands, curriculum, lessons and notebooks."""
    return Path(str(files("python_assist") / "content"))


def home() -> Path:
    """Your data folder, for progress and the notebook workspace.

    It defaults to ``%USERPROFILE%\\.pyassist``, outside AppData on purpose: programs
    started from the Claude desktop app's terminal have their AppData writes redirected
    into the app's private copy. Set ``PYASSIST_HOME`` to move it.
    """
    override = os.environ.get("PYASSIST_HOME")
    path = Path(override).expanduser() if override else Path.home() / ".pyassist"
    path.mkdir(parents=True, exist_ok=True)
    return path


def workspace() -> Path:
    """Where your own, editable copies of the notebooks live."""
    path = home() / "workspace"
    path.mkdir(parents=True, exist_ok=True)
    return path
