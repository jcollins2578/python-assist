"""Compare the Claude Code command entries with your installed claude, and with the docs.

A snapshot records the names that ``claude --help`` and the official commands page listed
when the entries were last checked, so a sync reports only what changed since then. It
holds names only: no text from either source is copied.
"""

from __future__ import annotations

import difflib
import re
import shutil
import subprocess
import tomllib
import urllib.request
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from python_assist.content import Command
from python_assist.paths import content_dir

COMMANDS_PAGE = "https://code.claude.com/docs/en/commands.md"
SNAPSHOT_NAME = "claude-code-snapshot.toml"
CLI_KINDS = frozenset({"cli", "flag"})
# Every command-line program has these, so they need no entry of their own.
NO_ENTRY_NEEDED = frozenset({"-h", "--help", "help"})

_OPTION = re.compile(r"(?<![\w-])(-{1,2}[A-Za-z][\w-]*)")
_VERSION = re.compile(r"\d+\.\d+\.\d+")
_ROW = re.compile(r"^\|\s*`(/[a-z][a-z0-9:-]*)")
_SLASH = re.compile(r"`(/[a-z][a-z0-9:-]*)`")
_ALIASES = re.compile(r"Alias(?:es)?:\s*((?:`/[a-z][a-z0-9:-]*`(?:,\s*|\s+and\s+|\s+or\s+)?)+)")

SNAPSHOT_HEADER = """\
# The names Claude Code listed when the claude-code command entries were last checked:
# options and commands from claude --help, and slash commands (with their aliases) from the
# official commands page. pyassist sync reports what changed since. Names only, no text.
# Update it after reviewing a sync: pyassist sync --docs --save
"""


@dataclass(frozen=True)
class Names:
    """The names one version of Claude Code lists."""

    version: str
    options: frozenset[str] = frozenset()
    commands: frozenset[str] = frozenset()
    slash: frozenset[str] = frozenset()

    @property
    def cli(self) -> frozenset[str]:
        return self.options | self.commands


@dataclass(frozen=True)
class Report:
    """What changed in one source since the snapshot, and the entries that affects."""

    # (entry id, the name it uses that the source no longer lists, a likely new name or "")
    review: tuple[tuple[str, str, str], ...]
    added: tuple[str, ...]
    removed: tuple[str, ...]
    uncovered: tuple[str, ...]

    @property
    def clean(self) -> bool:
        return not (self.review or self.added or self.removed)


# Reading the sources ------------------------------------------------------------------------


def parse_help(text: str) -> tuple[frozenset[str], frozenset[str]]:
    """The options and commands listed by ``claude --help``.

    Option and command lines are indented two spaces; deeper lines continue a description.
    """
    options: set[str] = set()
    commands: set[str] = set()
    section = ""
    for line in text.splitlines():
        stripped = line.strip()
        if stripped in {"Options:", "Commands:", "Arguments:"}:
            section = stripped
            continue
        if not stripped or not line.startswith("  ") or line.startswith("   "):
            continue
        if section == "Options:" and stripped.startswith("-"):
            head = re.split(r"\s{2,}|<|\[", stripped, maxsplit=1)[0]
            options.update(_OPTION.findall(head))
        elif section == "Commands:":
            commands.update(stripped.split()[0].split("|"))
    return frozenset(options), frozenset(commands)


def read_installed() -> Names | None:
    """Run ``claude --version`` and ``claude --help``; None when claude is not on PATH."""
    claude = shutil.which("claude")
    if claude is None:
        return None
    outputs = []
    for flag in ("--version", "--help"):
        done = subprocess.run(
            [claude, flag],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
            check=False,
        )
        outputs.append(done.stdout)
    match = _VERSION.search(outputs[0])
    options, commands = parse_help(outputs[1])
    return Names(version=match.group(0) if match else "unknown", options=options, commands=commands)


def documented_slash_commands(page: str) -> frozenset[str]:
    """The slash commands in the official commands page's tables, with their aliases."""
    names: set[str] = set()
    for line in page.splitlines():
        row = _ROW.match(line)
        if row is None:
            continue
        names.add(row.group(1))
        for aliases in _ALIASES.finditer(line):
            names.update(_SLASH.findall(aliases.group(1)))
    return frozenset(names)


def fetch_commands_page(url: str = COMMANDS_PAGE, timeout: float = 30) -> str:
    """Download the commands page in Markdown: one plain request that sends nothing about you."""
    request = urllib.request.Request(url, headers={"User-Agent": "python-assist"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


# What the entries use ----------------------------------------------------------------------


def entry_names(command: Command) -> set[str]:
    """The options and subcommands an entry relies on, read from its syntax and aliases."""
    names: set[str] = set()
    for text in (command.syntax, *command.aliases):
        tokens = text.split()
        if "claude" not in tokens:
            continue
        after = tokens[tokens.index("claude") + 1 :]
        if after and after[0][0].isalpha():
            names.add(after[0])
        names.update(token for token in after if _OPTION.fullmatch(token))
    return names


def slash_names(command: Command) -> set[str]:
    """The slash commands an entry names: its syntax and aliases that start with /."""
    names = set()
    for text in (command.syntax, *command.aliases):
        words = text.split()
        if words and words[0].startswith("/"):
            names.add(words[0])
    return names


def cli_used(entries: Iterable[Command]) -> dict[str, set[str]]:
    used = {}
    for entry in entries:
        if entry.tool == "claude-code" and entry.kind in CLI_KINDS:
            names = entry_names(entry)
            if names:
                used[entry.id] = names
    return used


def slash_used(entries: Iterable[Command]) -> dict[str, set[str]]:
    return {
        entry.id: slash_names(entry)
        for entry in entries
        if entry.tool == "claude-code" and entry.kind == "slash"
    }


# Comparing ------------------------------------------------------------------------------------


def compare(used: dict[str, set[str]], current: frozenset[str], previous: frozenset[str]) -> Report:
    """Entries that use names the source no longer lists, and what changed since ``previous``.

    A renamed option shows up as a name that is gone plus one that is new, so the guess for
    a missing name comes from the new names only.
    """
    covered = set().union(*used.values())
    added = sorted(current - previous)
    review = []
    for entry_id, names in used.items():
        for name in sorted(names - current):
            guess = difflib.get_close_matches(name, added, n=1, cutoff=0.6)
            review.append((entry_id, name, guess[0] if guess else ""))
    return Report(
        review=tuple(review),
        added=tuple(added),
        removed=tuple(sorted(previous - current)),
        uncovered=tuple(sorted(current - covered - NO_ENTRY_NEEDED)),
    )


def compare_cli(entries: Iterable[Command], installed: Names, snapshot: Names) -> Report:
    return compare(cli_used(entries), installed.cli, snapshot.cli)


def compare_docs(entries: Iterable[Command], documented: frozenset[str], snapshot: Names) -> Report:
    return compare(slash_used(entries), documented, snapshot.slash)


# The snapshot -------------------------------------------------------------------------------


def snapshot_file() -> Path:
    return content_dir() / SNAPSHOT_NAME


def load_snapshot(path: Path | None = None) -> Names:
    with (path or snapshot_file()).open("rb") as handle:
        raw = tomllib.load(handle)
    return Names(
        version=str(raw["version"]),
        options=frozenset(raw.get("options", ())),
        commands=frozenset(raw.get("commands", ())),
        slash=frozenset(raw.get("slash", ())),
    )


def snapshot_text(names: Names) -> str:
    def block(key: str, values: frozenset[str]) -> str:
        inner = "".join(f'    "{value}",\n' for value in sorted(values))
        return f"{key} = [\n{inner}]\n"

    return (
        f'{SNAPSHOT_HEADER}\nversion = "{names.version}"\n\n'
        + block("options", names.options)
        + "\n"
        + block("commands", names.commands)
        + "\n"
        + block("slash", names.slash)
    )


def save_snapshot(names: Names, path: Path | None = None) -> Path:
    target = path or snapshot_file()
    target.write_text(snapshot_text(names), encoding="utf-8", newline="\n")
    return target


def source_checkout() -> Path | None:
    """The repository folder when Python Assist runs from a source checkout, else None.

    Only there does saving a snapshot make sense: it becomes part of the next commit.
    """
    parents = content_dir().parents
    if len(parents) < 3:
        return None
    root = parents[2]
    try:
        with (root / "pyproject.toml").open("rb") as handle:
            name = tomllib.load(handle).get("project", {}).get("name")
    except (OSError, tomllib.TOMLDecodeError):
        return None
    return root if name == "python-assist" else None
