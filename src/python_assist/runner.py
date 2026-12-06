"""Run one script, now or each time you save it, and explain errors in plain words."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from python_assist.explain import Explanation, explain


@dataclass(frozen=True)
class RunResult:
    """What happened when a script ran."""

    command: tuple[str, ...]
    returncode: int
    stdout: str
    stderr: str
    seconds: float
    explanation: Explanation | None = None
    timed_out: bool = False


def project_root(path: Path) -> Path | None:
    """The nearest folder above the script that holds a pyproject.toml, if there is one."""
    for folder in path.resolve().parents:
        if (folder / "pyproject.toml").exists():
            return folder
    return None


def command_for(path: Path) -> tuple[list[str], Path]:
    """How to run a script: through uv inside a project, otherwise with this Python."""
    script = path.resolve()
    root = project_root(script)
    uv = shutil.which("uv")
    if root and uv:
        return [uv, "run", "python", str(script)], root
    return [sys.executable, str(script)], script.parent


def _text(value: str | bytes | None) -> str:
    if value is None:
        return ""
    return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else value


def run_once(path: Path, timeout: float = 120) -> RunResult:
    """Run the script once and capture what it printed."""
    command, cwd = command_for(path)
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    start = time.perf_counter()
    try:
        done = subprocess.run(
            command,
            cwd=cwd,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as expired:
        return RunResult(
            command=tuple(command),
            returncode=-1,
            stdout=_text(expired.stdout),
            stderr=_text(expired.stderr),
            seconds=time.perf_counter() - start,
            timed_out=True,
        )
    explanation = explain(done.stderr) if done.returncode != 0 else None
    return RunResult(
        command=tuple(command),
        returncode=done.returncode,
        stdout=done.stdout,
        stderr=done.stderr,
        seconds=time.perf_counter() - start,
        explanation=explanation,
    )


def watch(
    path: Path,
    on_result: Callable[[RunResult], None],
    changes: Iterable[object] | None = None,
    timeout: float = 120,
) -> None:
    """Run the script now, then again after every save, until you press Ctrl+C.

    ``changes`` lets tests stand in for the file watcher.
    """
    on_result(run_once(path, timeout))
    if changes is None:
        import watchfiles

        target = path.resolve()
        changes = watchfiles.watch(
            target.parent,
            watch_filter=lambda _change, changed: Path(changed).resolve() == target,
            recursive=False,
            debounce=400,
        )
    for _ in changes:
        on_result(run_once(path, timeout))
