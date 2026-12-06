"""``pyassist sync``: the Claude Code entries against claude --help and the commands page.

The samples below are written for these tests in the layout the real sources use; no test
runs claude or goes online.
"""

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from python_assist import sync
from python_assist.cli import app
from python_assist.content import Command, packaged

ROOT = Path(__file__).resolve().parents[1]
runner = CliRunner()

SAMPLE_HELP = """\
Usage: claude [options] [command] [prompt]

Arguments:
  prompt                     What to ask

Options:
  -c, --continue             Pick up the last conversation
  --long-option-name-that-wraps <value>
      A description on a line of its own, which mentions --not-an-option
  -p, --print                Answer once and stop; see
                             also --output-format
  --output-format <format>   How to print the answer
  --tools <tools...>         Which built-in tools to allow
  -h, --help                 Show help

Commands:
  doctor                     Check the installation
  update|upgrade             Install a newer version
  mcp                        Manage servers
"""

SAMPLE_PAGE = """\
# Commands

| Command | Purpose |
| :- | :- |
| `/clear [name]` | Start again. Aliases: `/reset`, `/new` |
| `/code-review [low\\|high]` | Review the diff. Alias: `/review` |
| `/cost` | Alias for `/usage` |
| `/usage` | Show what you have used |

Not a row: `/ghost`
"""


def entry(entry_id: str, syntax: str, kind: str = "flag", aliases=()) -> Command:
    return Command(
        id=entry_id,
        tool="claude-code",
        kind=kind,
        syntax=syntax,
        summary="A test entry.",
        example=syntax,
        where=("terminal",),
        tags=("test",),
        source="https://code.claude.com/docs/en/cli-reference",
        checked="1.0.0",
        aliases=tuple(aliases),
    )


def test_parse_help_reads_options_and_commands_only():
    options, commands = sync.parse_help(SAMPLE_HELP)
    assert options == {
        "-c",
        "--continue",
        "--long-option-name-that-wraps",
        "-p",
        "--print",
        "--output-format",
        "--tools",
        "-h",
        "--help",
    }
    assert commands == {"doctor", "update", "upgrade", "mcp"}


def test_entry_names_come_from_syntax_and_aliases():
    assert sync.entry_names(entry("a", "claude -p --output-format json")) == {
        "-p",
        "--output-format",
    }
    assert sync.entry_names(entry("b", 'Get-Content <file> | claude -p "<prompt>"', "cli")) == {
        "-p"
    }
    assert sync.entry_names(entry("c", "claude update", "cli", ["claude upgrade"])) == {
        "update",
        "upgrade",
    }
    assert sync.entry_names(entry("d", 'claude "<prompt>"', "cli")) == set()
    assert sync.entry_names(entry("e", "claude mcp list", "cli")) == {"mcp"}


def test_gate_sync_lists_real_differences():
    options, commands = sync.parse_help(SAMPLE_HELP)
    snapshot = sync.Names("1.0.0", options, commands)
    # The next version renames --continue and adds a command.
    newer = SAMPLE_HELP.replace("-c, --continue", "-c, --continue-last")
    newer += "  plugin                     Manage plugins\n"
    new_options, new_commands = sync.parse_help(newer)
    installed = sync.Names("1.1.0", new_options, new_commands)
    entries = [
        entry("claude-continue", "claude -c", aliases=["claude --continue"]),
        entry("claude-print", 'claude -p "<prompt>"', aliases=["claude --print"]),
    ]
    report = sync.compare_cli(entries, installed, snapshot)
    assert report.review == (("claude-continue", "--continue", "--continue-last"),)
    assert report.added == ("--continue-last", "plugin")
    assert report.removed == ("--continue",)
    assert not report.clean
    unchanged = sync.compare_cli(entries, snapshot, snapshot)
    assert unchanged.clean
    assert "--tools" in unchanged.uncovered
    assert "--help" not in unchanged.uncovered


def test_documented_slash_commands_include_aliases():
    assert sync.documented_slash_commands(SAMPLE_PAGE) == {
        "/clear",
        "/reset",
        "/new",
        "/code-review",
        "/review",
        "/cost",
        "/usage",
    }


def test_docs_flag_a_name_that_left_the_page():
    snapshot = sync.Names("1.0.0", slash=sync.documented_slash_commands(SAMPLE_PAGE))
    page = SAMPLE_PAGE.replace("Aliases: `/reset`, `/new`", "Alias: `/new`")
    page += "| `/recap` | Sum up the session |\n"
    entries = [entry("slash-clear", "/clear", "slash", ["/reset", "/new"])]
    report = sync.compare_docs(entries, sync.documented_slash_commands(page), snapshot)
    assert report.review == (("slash-clear", "/reset", ""),)
    assert report.added == ("/recap",)
    assert report.removed == ("/reset",)


def test_snapshot_round_trip(tmp_path):
    names = sync.Names(
        "2.0.0", frozenset({"-p", "--print"}), frozenset({"doctor"}), frozenset({"/clear"})
    )
    path = sync.save_snapshot(names, tmp_path / "snapshot.toml")
    assert sync.load_snapshot(path) == names
    assert b"\r\n" not in path.read_bytes()


def test_packaged_snapshot_has_every_name_the_entries_use():
    snapshot = sync.load_snapshot()
    entries = packaged().commands
    assert sync.compare_cli(entries, snapshot, snapshot).review == ()
    assert sync.compare_docs(entries, snapshot.slash, snapshot).review == ()


def test_source_checkout_is_this_repository():
    found = sync.source_checkout()
    assert found is not None
    assert found.resolve() == ROOT


# The command ----------------------------------------------------------------------------------


def same_as_snapshot(monkeypatch, options_change=None):
    snapshot = sync.load_snapshot()
    options = options_change(snapshot.options) if options_change else snapshot.options
    installed = sync.Names(snapshot.version, options, snapshot.commands)
    monkeypatch.setattr(sync, "read_installed", lambda: installed)
    return snapshot


def test_sync_with_no_changes(monkeypatch):
    same_as_snapshot(monkeypatch)
    result = runner.invoke(app, ["sync"])
    assert result.exit_code == 0, result.output
    assert "No changes since" in result.output


def test_sync_flags_an_entry_whose_option_is_gone(monkeypatch):
    same_as_snapshot(monkeypatch, lambda options: options - {"--continue"})
    result = runner.invoke(app, ["sync"])
    assert result.exit_code == 1
    assert "claude-continue uses --continue" in result.output
    assert "gone" in result.output


def test_sync_docs_reads_the_page(monkeypatch):
    snapshot = same_as_snapshot(monkeypatch)
    page = "\n".join(f"| `{name}` | x |" for name in sorted(snapshot.slash | {"/brand-new"}))
    monkeypatch.setattr(sync, "fetch_commands_page", lambda: page)
    result = runner.invoke(app, ["sync", "--docs"])
    assert result.exit_code == 0, result.output
    assert "/brand-new" in result.output


def test_sync_without_claude(monkeypatch):
    monkeypatch.setattr(sync, "read_installed", lambda: None)
    result = runner.invoke(app, ["sync"])
    assert result.exit_code == 1
    assert "not on PATH" in result.output


def test_sync_save_writes_only_in_a_source_checkout(monkeypatch, tmp_path):
    target = tmp_path / "snapshot.toml"
    target.write_bytes(sync.snapshot_file().read_bytes())
    snapshot = sync.load_snapshot(target)
    monkeypatch.setattr(sync, "snapshot_file", lambda: target)
    newer = sync.Names("9.9.9", snapshot.options | {"--brand-new"}, snapshot.commands)
    monkeypatch.setattr(sync, "read_installed", lambda: newer)
    monkeypatch.setattr(sync, "source_checkout", lambda: tmp_path)
    result = runner.invoke(app, ["sync", "--save", "--yes"])
    assert result.exit_code == 0, result.output
    saved = sync.load_snapshot(target)
    assert saved.version == "9.9.9"
    assert "--brand-new" in saved.options
    assert saved.slash == snapshot.slash
    monkeypatch.setattr(sync, "source_checkout", lambda: None)
    refused = runner.invoke(app, ["sync", "--save", "--yes"])
    assert refused.exit_code == 1
    assert "nothing was saved" in refused.output
