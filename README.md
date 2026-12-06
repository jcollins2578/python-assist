# Python Assist

Learn Python and Claude Code, try each Python concept live, and turn what works into new
open-source projects, all from one command: `pyassist`.

> Status: v0.1 in progress. Windows and PowerShell first.

## What it does

| Mode | Command | What happens |
| --- | --- | --- |
| Look up | `pyassist how "pick up where I left off"` | Ranked commands for Claude Code, Python, uv, git, the GitHub CLI and PowerShell, each with an example and the official link |
| Learn | `pyassist learn` | Shows your next lesson; `pyassist learn --list` shows them all |
| Explore | `pyassist explore lists` | Opens a live marimo notebook: edit the code or move a slider and the results update |
| Build | `pyassist doctor` | Checks a project for what an open-source Python project needs, and names the fix for each gap |

Run `pyassist` with no arguments for a menu of the same choices.

## Install

You need [uv](https://docs.astral.sh/uv/).

```powershell
git clone <repository URL>
cd python-assist
uv sync
uv run pyassist
```

To make `pyassist` a command in every terminal:

```powershell
uv tool install --editable .
```

## Development

```powershell
uv run pytest
uv run ruff check .
uv run ruff format .
```

Conventions are in `CLAUDE.md`, the plan in `SCOPE.md`, and release notes in `CHANGELOG.md`.

## License

Code, including the notebooks, is under the MIT license (`LICENSE`). Lesson text, command
explanations and review cards are under CC BY 4.0 (`src/python_assist/content/LICENSE.md`).

Python Assist is an independent project, not made or endorsed by Anthropic. "Claude Code"
names Anthropic's coding tool, which Python Assist helps you learn.
