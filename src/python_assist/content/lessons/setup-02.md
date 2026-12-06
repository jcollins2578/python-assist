+++
id = "setup-02"
track = "setup"
title = "Python through uv"
minutes = 20
commands = [
    "uv-python-list",
    "uv-python-install",
    "uv-init-package",
    "uv-add",
    "uv-sync",
    "uv-run",
    "uv-run-python",
    "pytest-run",
    "marimo-edit",
]
+++

uv is the one tool you need for Python: it installs Python versions, creates projects,
adds packages and runs your code. The rule for this course is simple: **every project
runs through uv**, never through whichever `python` happens to be on `PATH`.

## Python versions

```powershell
uv python list              # what is installed, and what uv can download
uv python install 3.14      # install a version
python3.14 --version        # uv also adds a command named after the version
```

Run installs like these from your own Windows Terminal. Terminals built into other apps
may keep files written to AppData in a private copy that your own terminals never see.

## A new project

```powershell
uv init --package hello
cd hello
```

That creates:

| File | What it is |
| --- | --- |
| `pyproject.toml` | The project's name, version, Python version and packages |
| `.python-version` | The Python version uv uses here |
| `src/hello/__init__.py` | Your code, as a package other code can import |
| `README.md` | What the project is and how to use it |

The first `uv run` or `uv sync` adds two more: `.venv`, the project's own Python
environment, and `uv.lock`, the exact version of every package. Commit `uv.lock`; never
commit `.venv`.

## Packages

```powershell
uv add requests             # a package your code needs
uv add --dev pytest ruff    # tools you need only while developing
uv remove requests
uv sync                     # install exactly what uv.lock lists
```

`uv add` edits `pyproject.toml`, updates `uv.lock` and installs, all in one step.

## Running code

```powershell
uv run hello                # the command defined in pyproject.toml
uv run python               # an interactive Python prompt in this environment
uv run pytest               # the tests
uv run ruff check .         # common mistakes and style problems
```

`uv run` makes sure the environment matches `pyproject.toml`, then runs the command
inside it. Nothing to activate, so the script policy from setup-01 never gets in the way.

The interactive prompt is the quickest way to try a single line. Type `exit` to leave.

## Exploring with notebooks

To try ideas and see results update as you type, use a marimo notebook:

```powershell
uv add --dev marimo
uv run marimo edit explore.py
```

`pyassist explore` opens Python Assist's concept notebooks the same way.

## Try it

1. Run `uv python list` and find the versions marked as installed.
2. Create a project with `uv init --package hello`, then run `uv run hello`.
3. Add pytest as a development tool and run `uv run pytest` (it finds no tests yet).
4. Start `uv run python`, type `2 ** 10`, then `exit`.
5. Open `pyproject.toml` and find the lines that `uv add` changed.
