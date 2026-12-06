# Python Assist

Learn Python and Claude Code, try each Python concept live, practise with exercises that check
themselves, and turn what works into new open-source projects, all from one command:
`pyassist`.

> Status: v0.3. Windows and PowerShell first.

## What it does

| Mode | Command | What happens |
| --- | --- | --- |
| Look up | `pyassist how "pick up where I left off"` | Ranked commands for Claude Code, Python, uv, git, the GitHub CLI and PowerShell, each with an example and the official link |
| Learn | `pyassist learn` | Shows your next lesson; `pyassist learn --list` shows them all |
| Explore | `pyassist explore lists` | Opens a live marimo notebook: edit the code or move a slider and the results update |
| Practice | `pyassist practice` | Sets up your next exercise and shows what to write |
| Practice | `pyassist check`, `pyassist hint` | Runs the exercise's checks on your code and explains failures in plain words; hints come one at a time |
| Practice | `pyassist try demo.py --watch` | Runs a script again every time you save it, and explains errors |
| Review | `pyassist cards` | Exports the review cards as an Anki deck |
| Progress | `pyassist status` | Shows what you have finished and where your files are |
| Build | `pyassist new parcel-tools` | Creates a project with uv, ready to be open source: license, README, CLAUDE.md, tests and CI, printing each command as it runs |
| Build | `pyassist add logging` | Adds a tested pattern to your project: shows every file first, asks, and never overwrites |
| Build | `pyassist patterns --new csv-io` | Starts your own pattern from a working skeleton |
| Build | `pyassist doctor` | Checks a project for what an open-source Python project needs, and names the fix for each gap |

Run `pyassist` with no arguments for a menu of the same choices. Your progress and your copies
of the notebooks and exercises live in `%USERPROFILE%\.pyassist`; set `PYASSIST_HOME` to move
them.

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

Code, including the notebooks and the exercises' code, is under the MIT license (`LICENSE`).
Lesson text, command explanations, exercise tasks and hints, and review cards are under
CC BY 4.0 (`src/python_assist/content/LICENSE.md`). Dependencies keep their own licenses;
genanki, used for the Anki export, depends on frozendict, which is LGPL-3.0.

Python Assist is an independent project, not made or endorsed by Anthropic. "Claude Code"
names Anthropic's coding tool, which Python Assist helps you learn.
