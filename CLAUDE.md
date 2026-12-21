# CLAUDE.md: Python Assist

Python Assist is a Typer command-line app (`pyassist`) that teaches Python and Claude Code,
opens marimo notebooks for live exploration, runs self-checking exercises, creates projects and
adds tested patterns to them, checks projects for open-source readiness, asks the user's own
Claude Code with its tools off, and keeps the Claude Code entries in sync. The plan is in
`SCOPE.md`; each release has a checklist in `docs/` (`v0.1-checklist.md` to `v1.0-checklist.md`).
The repository is meant to be public: people contribute through `CONTRIBUTING.md`, and nothing
about one person's computer belongs in a tracked file. Keep that in `CLAUDE.local.md`, which git
ignores.

## Commands

- `uv run pyassist ...`: run the CLI from the repository.
- `uv run pytest`: engine and content tests. They must pass before every commit.
- `uv run ruff check .` and `uv run ruff format .`: lint and format.

## Running uv from the Claude desktop app on Windows

The Claude desktop app on Windows is an MSIX package: AppData writes from the shell it starts
can land in the app's private copy, invisible to your own terminals. uv keeps its Pythons,
tools and cache in AppData, so before any uv command there, set:

```powershell
$env:UV_PYTHON_INSTALL_DIR = "$env:USERPROFILE\.local\share\uv\python"
$env:UV_TOOL_DIR = "$env:USERPROFILE\.local\share\uv\tools"
$env:UV_CACHE_DIR = "$env:USERPROFILE\.cache\uv"
```

`CLAUDE.local.md` may name other folders for one computer; follow it when it does.

## Layout

- `src/python_assist/`: the engine. `cli.py` (commands and menu), `content.py` (load and
  validate content), `search.py` (ranking for `how`), `lessons.py`, `progress.py` (SQLite),
  `notebooks.py` (marimo), `practice.py` (exercises), `check_plugin.py` (the pytest plugin
  behind `check`), `explain.py` (error advice), `runner.py` (`try --watch`), `anki.py`
  (card export), `patterns.py` (`add`), `projects.py` (`new`), `doctor.py`, `paths.py`,
  `bridge.py` (`ask`: `claude -p` with no tools or MCP servers, the tutor rules as the whole
  system prompt, the answer read from the streamed messages), `sync.py` (`sync`) and
  `concepts.py` (`concepts`: reads a file with `ast`, so nothing runs, and maps imports and
  syntax to notebook ids; a test checks every id it can name is a notebook).
- `src/python_assist/content/`: `curriculum.toml` (the single source of truth for tracks,
  lessons and notebooks), `commands/*.toml`, `lessons/*.md`, `notebooks/*.py`,
  `exercises/<id>/`, `cards/*.yml`, `patterns/<id>/` (plus `_skeleton`), `templates/project/`,
  `claude-code-snapshot.toml` (the names `sync` compares against).
- `tests/`: engine tests and content tests.

## Content rules

- Write every explanation fresh. Never copy Anthropic's or Python's documentation; link the
  official page in `source` instead.
- Every command entry has `id`, `tool`, `kind`, `syntax`, `summary`, `example`, `where`,
  `tags`, `source` and `checked` (the version of the tool it was checked against).
- Check Claude Code entries against `claude --help` and the official commands page for the
  version recorded in `checked`. After a Claude Code update, `uv run pyassist sync --docs`
  lists what changed; once the entries are updated, `uv run pyassist sync --docs --save`
  records the new names in `claude-code-snapshot.toml`. A content test requires every name
  an entry uses to be in the snapshot.
- Examples must work in Windows PowerShell 5.1. It drops a bare `""` argument before the
  program sees it, so write an empty value as `'""'`; a content test checks every example.
- Notebooks are marimo files. Each global name is defined in exactly one cell, and every
  notebook must run as a plain script (`python notebook.py`); a content test enforces this.
- A notebook's file name must not match a module Python can import: the workspace copies
  share one folder, so a `dataclasses.py` would hide the real module from every notebook.
  The id can differ from the file name (`dataclasses` lives in `data_classes.py`); a content
  test checks this.
- Lessons are Markdown with TOML front matter between `+++` lines, and must be listed in
  `curriculum.toml`. A lesson may name `notebooks` and one `exercise`. Track 2 lessons work
  in the practice project that cc-01 creates with `pyassist new claude-practice`; a lesson
  without an exercise is finished with `pyassist learn <id> --done`, which `learn` prints.
- An exercise folder holds `exercise.toml` (id, title, lesson, module, task, at least two
  hints, and optionally notebook and `support`), `starter.py`, `reference.py` and
  `test_exercise.py`. Every check is a test function whose docstring says in plain words what
  is expected. The starter must fail and the reference must pass; content tests enforce both.
  A starter may import modules its task needs before using them (ruff allows that only in
  starters).
- `support` lists files the checks need next to the learner's file, such as the module
  py-11's tests check or an example input. Like the checks, they are copied again on every
  `practice` and `check`.
- The GIS pack needs the `gis` extra (shapely, pyproj), also in the dev group so CI runs it.
  A GIS notebook's first cell imports them inside `try` and, when they are missing, stops
  with `mo.stop` and says how to install the extra. Code meant to run inside QGIS must parse
  as Python 3.12, QGIS's own version. Exercises build GeoPackages in `tmp_path` rather than
  shipping binary files.
- Review cards are `cards/<track>.yml` in learning-lab's style: `q` and `a`, habits and traps
  rather than things you can look up.
- A pattern folder holds `pattern.toml` (id, title, summary, notes, lesson, dependencies,
  dev_dependencies, and one `[[file]]` per template) and `.tmpl` files. Templates use
  `${package}`, `${name}`, `${version}`, `${python}`, `${year}` and `${author}`; anything
  else, such as GitHub's `${{ }}`, is left alone. Every code pattern ships with tests that
  pass once added, offline: a content test adds them all to a scratch project, runs them, and
  lints them with ruff's default rules (0.17's include PYI034 and RUF012). A pattern that
  needs a package also needs it in this repository's dev group, so the content test can
  run its tests (openpyxl, for `spreadsheets`). `add` never overwrites a file.

## Code rules

- Python 3.12 or later, type hints, standard library first. Explain any new dependency in
  the commit message.
- Never write into AppData. User data lives in `PYASSIST_HOME` (default `%USERPROFILE%\.pyassist`).
- A command that would change a user's files shows the change and asks first.
- Only `ask` (through the user's own `claude`) and `sync --docs` go online, and `ask` shows
  everything it sends first. Tests never run `claude` or go online: they replace
  `bridge._run`, `bridge.claude_path`, `sync.read_installed` or `sync.fetch_commands_page`.

## Releases

- The version lives only in `pyproject.toml`; `__version__` reads it from the installed
  metadata. Change it with `uv version`, which also updates `uv.lock`.
- A release adds a dated `## X.Y.Z (YYYY-MM-DD)` section to `CHANGELOG.md`, from what
  **Unreleased** collected, and is tagged `vX.Y.Z`. `tests/test_release.py` checks the version,
  the changelog section, the community files (CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, the
  issue and pull request templates) and the project links. A slow test checks that the wheel
  holds every package file, because a plain `uv tool install` gets only what the wheel holds.
- CI also installs a fresh clone with `uv tool install .` on Windows and runs a few commands.
- Once CI passes on the release commit, tag it and push the tag, run `uv build` in a fresh
  clone of the tag, and publish both files with `gh release create vX.Y.Z --verify-tag`,
  using the changelog's section as the notes. `docs/v1.0-checklist.md` records how 1.0.0
  was released.
