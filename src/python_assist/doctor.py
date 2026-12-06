"""Check a project, and this computer, for what an open-source Python project needs."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tomllib
from dataclasses import dataclass
from pathlib import Path

OK, FIX, TIP = "ok", "fix", "tip"

INSTALL_HINTS = {
    "uv": "https://docs.astral.sh/uv/getting-started/installation/",
    "claude": "https://code.claude.com/docs",
    "git": "https://git-scm.com/downloads",
    "gh": "https://cli.github.com",
}
LICENSE_FILES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
README_FILES = ("README.md", "README.rst", "README.txt", "README")
BORROWED_PYTHONS = (("inkscape", "Inkscape"), ("qgis", "QGIS"))


@dataclass(frozen=True)
class Finding:
    """One result: ``ok``, ``fix`` (needed for an open-source project) or ``tip``."""

    level: str
    message: str
    action: str = ""


def fixes(findings: list[Finding]) -> list[Finding]:
    """Only the findings that need fixing."""
    return [finding for finding in findings if finding.level == FIX]


def _run(
    command: list[str], cwd: Path | None = None, timeout: float = 30
) -> subprocess.CompletedProcess[str] | None:
    """Run a command and capture its output; None when it cannot start or takes too long."""
    try:
        return subprocess.run(
            command,
            cwd=cwd,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None


# Project checks ---------------------------------------------------------------------------


def check_project(path: Path, run_tests: bool = False) -> list[Finding]:
    """Everything ``pyassist doctor`` checks inside a project folder."""
    path = path.resolve()
    return [
        _pyproject(path),
        _environment(path),
        *_git(path),
        _gitignore(path),
        _tests(path, run_tests),
        _license(path),
        _readme(path),
        _ci(path),
        _claude_md(path),
    ]


def _pyproject(path: Path) -> Finding:
    file = path / "pyproject.toml"
    if not file.exists():
        return Finding(FIX, "no pyproject.toml", "uv init --package")
    try:
        data = tomllib.loads(file.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        return Finding(FIX, f"pyproject.toml does not parse: {error}", "fix the line it names")
    project = data.get("project", {})
    dynamic = project.get("dynamic", [])
    missing = [
        key
        for key in ("name", "version", "requires-python")
        if key not in project and key not in dynamic
    ]
    if missing:
        return Finding(FIX, f"pyproject.toml has no {', '.join(missing)} in [project]", "add them")
    version = project.get("version", "dynamic version")
    return Finding(
        OK,
        f"pyproject.toml: {project['name']} {version}, Python {project['requires-python']}",
    )


def _venv_python(venv: Path) -> Path:
    return venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _environment(path: Path) -> Finding:
    venv = path / ".venv"
    config = venv / "pyvenv.cfg"
    if not config.exists():
        return Finding(FIX, "no .venv environment", "uv sync")
    values: dict[str, str] = {}
    for line in config.read_text(encoding="utf-8", errors="replace").splitlines():
        key, sep, value = line.partition("=")
        if sep:
            values[key.strip()] = value.strip()
    base = values.get("home", "")
    version = values.get("version_info") or values.get("version") or "?"
    result = _run([str(_venv_python(venv)), "-c", "import sys; print(sys.version.split()[0])"])
    if result and result.returncode == 0 and result.stdout.strip():
        version = result.stdout.strip()
    lowered = base.lower()
    for needle, label in BORROWED_PYTHONS:
        if needle in lowered:
            return Finding(
                FIX,
                f"the environment uses {label}'s Python ({version})",
                "delete .venv, then run: uv sync",
            )
    origin = "uv" if re.search(r"[\\/]uv[\\/]python", lowered) else base or "an unknown base"
    return Finding(OK, f"Python {version} from {origin}")


def _git(path: Path) -> list[Finding]:
    if not (path / ".git").exists():
        return [Finding(FIX, "not a git repository", "git init")]
    if not shutil.which("git"):
        return [Finding(TIP, "a git repository, but git is not on PATH", INSTALL_HINTS["git"])]
    findings: list[Finding] = []
    count = _run(["git", "rev-list", "--count", "HEAD"], cwd=path)
    if count and count.returncode == 0 and count.stdout.strip().isdigit():
        number = int(count.stdout.strip())
        findings.append(Finding(OK, f"git repository, {number} commit{'' if number == 1 else 's'}"))
    else:
        findings.append(
            Finding(
                TIP,
                "git repository with no commits yet",
                'git add -A; git commit -m "First commit"',
            )
        )
    remotes = _run(["git", "remote"], cwd=path)
    if remotes and remotes.returncode == 0 and not remotes.stdout.strip():
        findings.append(
            Finding(
                TIP, "no remote repository", "gh repo create <name> --private --source . --push"
            )
        )
    return findings


def _gitignore(path: Path) -> Finding:
    file = path / ".gitignore"
    if not file.exists():
        return Finding(FIX, "no .gitignore", "create one that lists .venv and __pycache__/")
    lines = {
        line.strip().strip("/")
        for line in file.read_text(encoding="utf-8", errors="replace").splitlines()
    }
    if ".venv" not in lines:
        return Finding(FIX, ".gitignore does not list .venv", "add the line: .venv")
    return Finding(OK, ".gitignore keeps .venv out of git")


def _pytest_summary(output: str) -> str:
    for line in reversed(output.strip().splitlines()):
        if re.search(r"\b(passed|failed|error|errors|no tests ran)\b", line):
            return line.strip(" =")
    return "no summary"


def _tests(path: Path, run: bool) -> Finding:
    folder = path / "tests"
    files = sorted(folder.glob("test_*.py")) if folder.is_dir() else []
    if not files:
        return Finding(
            FIX, "no tests (tests/test_*.py)", "add tests/test_<module>.py, then uv run pytest"
        )
    if not run:
        plural = "" if len(files) == 1 else "s"
        return Finding(OK, f"tests: {len(files)} test file{plural} (run them with --run-tests)")
    result = _run(["uv", "run", "pytest", "-q"], cwd=path, timeout=900)
    if result is None:
        return Finding(FIX, "the tests could not run", "check that uv is installed")
    summary = _pytest_summary(result.stdout)
    if result.returncode == 0:
        return Finding(OK, f"tests: {summary} (uv run pytest)")
    return Finding(FIX, f"tests fail: {summary}", "uv run pytest")


def _license(path: Path) -> Finding:
    file = next((path / name for name in LICENSE_FILES if (path / name).exists()), None)
    if file is None:
        return Finding(FIX, "no LICENSE file", "choose one at https://choosealicense.com")
    head = file.read_text(encoding="utf-8", errors="replace")[:500]
    if "MIT License" in head:
        kind = "MIT"
    elif "Apache License" in head:
        kind = "Apache-2.0"
    elif "GNU GENERAL PUBLIC LICENSE" in head:
        kind = "GPL"
    else:
        kind = "present"
    return Finding(OK, f"LICENSE: {kind}")


def _readme(path: Path) -> Finding:
    file = next((path / name for name in README_FILES if (path / name).exists()), None)
    if file is None:
        return Finding(
            FIX, "no README", "add README.md: what it does, how to install it, how to use it"
        )
    text = file.read_text(encoding="utf-8", errors="replace")
    if not re.search(r"^#+\s.*install", text, flags=re.IGNORECASE | re.MULTILINE):
        return Finding(
            TIP, f"{file.name} has no Install section", "add a heading such as: ## Install"
        )
    return Finding(OK, f"{file.name} has an Install section")


def _ci(path: Path) -> Finding:
    folder = path / ".github" / "workflows"
    files = sorted([*folder.glob("*.yml"), *folder.glob("*.yaml")]) if folder.is_dir() else []
    if not files:
        return Finding(
            FIX, "no CI workflow", "add .github/workflows/ci.yml to run the tests on GitHub"
        )
    return Finding(OK, f"CI workflow: {', '.join(file.name for file in files)}")


def _claude_md(path: Path) -> Finding:
    if (path / "CLAUDE.md").exists():
        return Finding(OK, "CLAUDE.md guides Claude Code in this project")
    return Finding(TIP, "no CLAUDE.md", "run /init inside Claude Code")


# Machine checks ---------------------------------------------------------------------------


def check_machine() -> list[Finding]:
    """Checks about this computer. They never count as fixes for a project."""
    findings = [
        _python_on_path(),
        _tool_version("uv", ["uv", "--version"]),
        _tool_version("Claude Code", ["claude", "--version"]),
        _tool_version("git", ["git", "--version"]),
        _git_author(),
        _tool_version("GitHub CLI", ["gh", "--version"]),
    ]
    if os.name == "nt":
        findings.append(_execution_policy())
    return [finding for finding in findings if finding is not None]


def _python_on_path() -> Finding:
    found = shutil.which("python")
    if not found:
        return Finding(TIP, "no `python` on PATH", "use uv run python inside a project")
    lowered = found.lower()
    for needle, label in BORROWED_PYTHONS:
        if needle in lowered:
            return Finding(
                TIP,
                f"`python` on PATH is {label}'s copy ({found})",
                "use uv run python inside a project",
            )
    if "windowsapps" in lowered:
        return Finding(TIP, "`python` on PATH is the Microsoft Store shortcut", "use uv run python")
    return Finding(OK, f"`python` on PATH: {found}")


def _tool_version(label: str, command: list[str]) -> Finding:
    if not shutil.which(command[0]):
        return Finding(TIP, f"{label} is not on PATH", INSTALL_HINTS.get(command[0], ""))
    result = _run(command)
    text = ((result.stdout or result.stderr) if result else "").strip()
    if not result or result.returncode != 0 or not text:
        return Finding(TIP, f"{label} is on PATH but did not report a version")
    return Finding(OK, text.splitlines()[0])


def _git_author() -> Finding | None:
    if not shutil.which("git"):
        return None
    result = _run(["git", "config", "--global", "user.name"])
    if result and result.returncode == 0 and result.stdout.strip():
        return Finding(OK, "git has a global author name")
    return Finding(
        TIP,
        "git has no global author, so each repository needs its own",
        'git config --global user.name "Your Name"',
    )


def _execution_policy() -> Finding | None:
    script = (
        "Get-ExecutionPolicy -List | ForEach-Object { '{0}={1}' -f $_.Scope, $_.ExecutionPolicy }"
    )
    result = _run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], timeout=60)
    if not result or result.returncode != 0:
        return None
    scopes = dict(item.split("=", 1) for item in result.stdout.split() if "=" in item)
    effective = "Restricted (the Windows default)"
    # The Process scope is skipped on purpose: it describes only the shell that ran this check.
    for scope in ("MachinePolicy", "UserPolicy", "CurrentUser", "LocalMachine"):
        value = scopes.get(scope, "Undefined")
        if value != "Undefined":
            effective = value
            break
    if effective.startswith(("Restricted", "AllSigned")):
        return Finding(
            TIP,
            f"PowerShell policy in your own windows: {effective}, "
            "so a venv's Activate.ps1 is blocked",
            "use uv run, which needs no activation",
        )
    return Finding(OK, f"PowerShell policy in your own windows: {effective}")
