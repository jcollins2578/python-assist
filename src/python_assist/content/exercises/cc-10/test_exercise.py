"""Checks for exercise cc-10. Each docstring says, in plain words, what is expected.

Each event below has the shape Claude Code sends a PreToolUse hook on standard input.
"""

import io
import json
import subprocess
import sys
from pathlib import Path

from guard import decide, deny, main

HERE = Path(__file__).parent


def event(tool: str, **details) -> dict:
    return {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": details}


def is_denied(decision) -> bool:
    return bool(decision) and decision["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_deny_builds_the_decision():
    """deny("why") gives the PreToolUse decision that blocks, with "why" as its reason."""
    assert deny("why") == {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "why",
        }
    }


def test_env_files_are_guarded():
    """Writing .env, or editing config/.env.local, is denied."""
    assert is_denied(decide(event("Write", file_path="C:/work/app/.env", content="KEY=1")))
    assert is_denied(decide(event("Edit", file_path="config/.env.local")))


def test_other_files_are_left_to_the_normal_check():
    """Editing src/app.py, or a file named environment.py, gives None."""
    assert decide(event("Edit", file_path="src/app.py")) is None
    assert decide(event("Write", file_path="src/environment.py")) is None


def test_recursive_deletes_are_guarded():
    """rm -rf in Bash, and Remove-Item -Recurse in PowerShell, are denied in any case."""
    assert is_denied(decide(event("Bash", command="rm -rf build")))
    assert is_denied(decide(event("PowerShell", command="Remove-Item .\\build -Recurse -Force")))
    assert is_denied(decide(event("PowerShell", command="remove-item dist -recurse")))


def test_ordinary_commands_are_left_alone():
    """uv run pytest, and Remove-Item on one file, give None."""
    assert decide(event("Bash", command="uv run pytest")) is None
    assert decide(event("PowerShell", command="Remove-Item notes.txt")) is None


def test_the_reason_says_what_to_do():
    """A denial's reason is a sentence of more than a few words, for Claude and for you."""
    decision = decide(event("Write", file_path=".env"))
    assert len(decision["hookSpecificOutput"]["permissionDecisionReason"].split()) > 3


def test_main_prints_a_decision(monkeypatch, capsys):
    """main reads a risky event from standard input and prints the deny decision as JSON."""
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(event("Bash", command="rm -rf /"))))
    assert main() == 0
    assert is_denied(json.loads(capsys.readouterr().out))


def test_main_prints_nothing_for_a_safe_event(monkeypatch, capsys):
    """For a safe event, main prints nothing and returns 0."""
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(event("Bash", command="git status"))))
    assert main() == 0
    assert capsys.readouterr().out == ""


def test_it_runs_as_a_hook():
    """Run as a script, guard.py reads the event piped in and prints the decision."""
    result = subprocess.run(
        [sys.executable, "guard.py"],
        cwd=HERE,
        input=json.dumps(event("Write", file_path=".env")),
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert is_denied(json.loads(result.stdout))
