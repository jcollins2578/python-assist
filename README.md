# Python Assist

Learn Python and Claude Code, try each Python concept live, practise with exercises that check
themselves, and turn what works into new open-source projects, all from one command:
`pyassist`.

> Status: v0.4, with v0.5's content complete: 42 lessons in five tracks, a GIS pack, 41
> notebooks and 33 exercises. Windows and PowerShell first.

## What it does

| Mode | Command | What happens |
| --- | --- | --- |
| Look up | `pyassist how "pick up where I left off"` | Ranked commands for Claude Code, Python, uv, git, the GitHub CLI and PowerShell, each with an example and the official link |
| Learn | `pyassist learn` | Shows your next lesson; `pyassist learn --list` shows them all |
| Learn | `pyassist learn gis-01` | The GIS pack: shapely, pyproj, GeoPackages, PyQGIS and a QGIS plugin you can test |
| Explore | `pyassist explore lists` | Opens a live marimo notebook: edit the code or move a slider and the results update |
| Explore | `pyassist concepts lib\labdcf.py` | Lists the Python concepts a real file uses, with the notebook and lesson for each; nothing in the file runs |
| Practice | `pyassist practice` | Sets up your next exercise and shows what to write |
| Practice | `pyassist check`, `pyassist hint` | Runs the exercise's checks on your code and explains failures in plain words; hints come one at a time |
| Practice | `pyassist try demo.py --watch` | Runs a script again every time you save it, and explains errors |
| Review | `pyassist cards` | Exports the review cards as an Anki deck |
| Progress | `pyassist status` | Shows what you have finished and where your files are |
| Build | `pyassist new parcel-tools` | Creates a project with uv, ready to be open source: license, README, CLAUDE.md, tests and CI, printing each command as it runs |
| Build | `pyassist add logging` | Adds a tested pattern to your project: shows every file first, asks, and never overwrites |
| Build | `pyassist patterns --new csv-io` | Starts your own pattern from a working skeleton |
| Build | `pyassist doctor` | Checks a project for what an open-source Python project needs, and names the fix for each gap |
| Ask | `pyassist ask "why does this import fail?"` | Shows exactly what it will send, then asks your own Claude Code with every tool off; `--file` and `--exercise` add your code |
| Ask | `pyassist check --ask`, `pyassist try demo.py --ask` | When something fails, sends your code with the failures or the error and asks for a hint, not the solution |
| Upkeep | `pyassist sync` | After a Claude Code update, lists what changed since the command entries were checked; `--docs` also reads the official commands page |

Run `pyassist` with no arguments for a menu of the same choices. Your progress and your copies
of the notebooks and exercises live in `%USERPROFILE%\.pyassist`; set `PYASSIST_HOME` to move
them.

## Asking Claude Code

`pyassist ask` runs your installed Claude Code once, as `claude -p`, from Python Assist's own
folder. Every tool and MCP server is off, so it can only answer: it cannot read your files or
run commands, which is why `ask` sends the code itself and shows you all of it first. Nothing
is saved as a session. A tutor's instructions replace Claude Code's usual system prompt: short
answers, a hint before any solution, and PowerShell commands.

Each answer ends with Claude Code's estimate of its cost at API prices; on a Claude plan it
counts toward your usage limits instead. `ask --print` prints the text without sending it, to
paste into the Claude desktop app, and the same text is printed for you if `claude` is
missing. Nothing else in Python Assist goes online, apart from `sync --docs` (one request
for the commands page) and the package installs you run.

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

The GIS pack (lessons gis-01 to gis-05) needs shapely and pyproj as well. Install the
`gis` extra instead:

```powershell
uv tool install --editable ".[gis]" --force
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
