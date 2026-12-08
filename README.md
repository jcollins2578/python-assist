# Python Assist

Learn Python and Claude Code, try each Python concept live, practise with exercises that check
themselves, and turn what works into new open-source projects, all from one command:
`pyassist`.

It is written for someone starting out on Windows with PowerShell, and every command and example
works there. It runs on Linux too.

## Install

You need [uv](https://docs.astral.sh/uv/) and [git](https://git-scm.com/). Then, in PowerShell:

```powershell
uv tool install git+https://github.com/jcollins2578/python-assist
pyassist
```

`pyassist` is now a command in every new terminal. The GIS pack (lessons gis-01 to gis-05)
needs shapely and pyproj as well; for it, install the `gis` extra instead:

```powershell
uv tool install "python-assist[gis] @ git+https://github.com/jcollins2578/python-assist" --force
```

To update later, run `uv tool upgrade python-assist`; it keeps the `gis` extra if you
installed it. To remove Python Assist, run `uv tool uninstall python-assist`; your progress
stays in `%USERPROFILE%\.pyassist` until you delete that folder.

[Claude Code](https://code.claude.com/docs/en/overview) is optional: Track 2's lessons and `pyassist ask`
use it. QGIS is optional too, for the GIS pack's PyQGIS lessons.

## Start

```powershell
pyassist learn                            # your next lesson
pyassist how "pick up where I left off"   # find a command
pyassist explore lists                    # a live notebook
```

Run `pyassist` with no arguments for a menu.

## What it does

| Mode | Command | What happens |
| --- | --- | --- |
| Look up | `pyassist how "pick up where I left off"` | Ranked commands for Claude Code, Python, uv, git, the GitHub CLI and PowerShell, each with an example and the official link |
| Learn | `pyassist learn` | Shows your next lesson; `pyassist learn --list` shows them all |
| Learn | `pyassist learn gis-01` | The GIS pack: shapely, pyproj, GeoPackages, PyQGIS and a QGIS plugin you can test |
| Explore | `pyassist explore lists` | Opens a live marimo notebook: edit the code or move a slider and the results update |
| Explore | `pyassist concepts my_script.py` | Lists the Python concepts a real file uses, with the notebook and lesson for each; nothing in the file runs |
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

Your progress and your copies of the notebooks and exercises live in `%USERPROFILE%\.pyassist`;
set `PYASSIST_HOME` to move them.

## What's inside

| Content | |
| --- | --- |
| 47 lessons | Track 0 Setup (4), Track 1 Python foundations (12), Track 2 Claude Code (10), Track 3 Building an open-source app (10), Track 4 Python with Claude Code (6), and the GIS pack (5) |
| 41 notebooks | From variables and loops to decorators, async code, a small web API, geometry and coordinate systems |
| 33 exercises | Each with a starter, checks written in plain words, and hints |
| 13 build patterns | Logging, settings, a CLI, SQLite, HTTP with retries, spreadsheets, a changelog, packaging, a QGIS plugin and more, each with its own tests |
| 107 review cards | Habits and traps, exported to Anki |
| 124 command entries | 59 for Claude Code, checked against version 2.1.337, and the rest for Python, uv, pytest, ruff, git, the GitHub CLI, PowerShell, QGIS and GDAL |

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
for the commands page) and the package installs you run. There is no telemetry.

## Develop

```powershell
git clone https://github.com/jcollins2578/python-assist
cd python-assist
uv sync
uv run pytest
uv run pyassist
```

`uv tool install --editable ".[gis]" --force` makes your `pyassist` command run this copy.
[CONTRIBUTING.md](CONTRIBUTING.md) explains how to add a command, lesson, notebook, exercise or
pattern. `CLAUDE.md` holds the conventions, `SCOPE.md` the original plan, and `CHANGELOG.md` the
release notes. Taking part means following the [code of conduct](CODE_OF_CONDUCT.md); security
problems go through private reporting, as [SECURITY.md](SECURITY.md) explains.

## License

Code, including the notebooks and the exercises' code, is under the MIT license (`LICENSE`).
Lesson text, command explanations, exercise tasks and hints, and review cards are under
CC BY 4.0 (`src/python_assist/content/LICENSE.md`). Dependencies keep their own licenses;
genanki, used for the Anki export, depends on frozendict, which is LGPL-3.0.

Python Assist is an independent project, not made or endorsed by Anthropic. "Claude Code"
names Anthropic's coding tool, which Python Assist helps you learn.
