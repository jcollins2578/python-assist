"""Exercise cc-10: a hook that guards your files. A reference solution."""

import json
import sys
from pathlib import Path


def deny(reason: str) -> dict:
    """The decision that blocks the planned action, with the reason Claude will see."""
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def decide(event: dict) -> dict | None:
    """A deny decision for .env edits and recursive deletes; None for everything else."""
    tool = event.get("tool_name")
    details = event.get("tool_input", {})
    if tool in ("Edit", "Write"):
        name = Path(details.get("file_path", "")).name
        if name == ".env" or name.startswith(".env."):
            return deny(".env files hold secrets: edit them yourself, outside Claude Code.")
    if tool in ("Bash", "PowerShell"):
        command = details.get("command", "").lower()
        if "rm -rf" in command or ("remove-item" in command and "-recurse" in command):
            return deny("Recursive deletes need a person: run it yourself if you mean it.")
    return None


def main() -> int:
    """Read the event from standard input and print the decision, if there is one."""
    event = json.load(sys.stdin)
    decision = decide(event)
    if decision:
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
