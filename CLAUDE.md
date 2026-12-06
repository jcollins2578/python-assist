# CLAUDE.md: Python Assist

Python Assist is a Typer command-line app (`pyassist`) that teaches Python and Claude Code,
opens marimo notebooks for live exploration, runs self-checking exercises, creates projects and
adds tested patterns to them, and checks projects for open-source readiness. The plan is in
`SCOPE.md`; each release has a checklist in `docs/` (`v0.1-checklist.md` to `v0.3-checklist.md`).

## Commands

- `uv run pyassist ...`: run the CLI from the repository.
- `uv run pytest`: engine and content tests. They must pass before every commit.
- `uv run ruff check .` and `uv run ruff format .`: lint and format.

## Running uv from Claude's shell on this PC

The Claude desktop app is an MSIX package: AppData writes from its shell land in the app's
private copy, invisible to the user's own terminals. Before any uv command there, set:

```powershell
$env:UV_PYTHON_INSTALL_DIR = "$env:USERPROFILE\.local\share\uv\python"
$env:UV_TOOL_DIR = "$env:USERPROFILE\.local\share\uv\tools"
$env:UV_CACHE_DIR = 'D:\Local\uv-cache'
```

## Layout

- `src/python_assist/`: the engine. `cli.py` (commands and menu), `content.py` (load and
  validate content), `search.py` (ranking for `how`), `lessons.py`, `progress.py` (SQLite),
  `notebooks.py` (marimo), `practice.py` (exercises), `check_plugin.py` (the pytest plugin
  behind `check`), `explain.py` (error advice), `runner.py` (`try --watch`), `anki.py`
  (card export), `patterns.py` (`add`), `projects.py` (`new`), `doctor.py`, `paths.py`.
- `src/python_assist/content/`: `curriculum.toml` (the single source of truth for tracks,
  lessons and notebooks), `commands/*.toml`, `lessons/*.md`, `notebooks/*.py`,
  `exercises/<id>/`, `cards/*.yml`, `patterns/<id>/` (plus `_skeleton`), `templates/project/`.
- `tests/`: engine tests and content tests.

## Content rules

- Write every explanation fresh. Never copy Anthropic's or Python's documentation; link the
  official page in `source` instead.
- Every command entry has `id`, `tool`, `kind`, `syntax`, `summary`, `example`, `where`,
  `tags`, `source` and `checked` (the version of the tool it was checked against).
- Check Claude Code entries against `claude --help` and the official commands page for the
  version recorded in `checked`.
- Examples must work in Windows PowerShell 5.1.
- Notebooks are marimo files. Each global name is defined in exactly one cell, and every
  notebook must run as a plain script (`python notebook.py`); a content test enforces this.
- Lessons are Markdown with TOML front matter between `+++` lines, and must be listed in
  `curriculum.toml`. A lesson may name `notebooks` and one `exercise`.
- An exercise folder holds `exercise.toml` (id, title, lesson, notebook, module, task, at least
  two hints), `starter.py`, `reference.py` and `test_exercise.py`. Every check is a test
  function whose docstring says in plain words what is expected. The starter must fail and
  the reference must pass; content tests enforce both.
- Review cards are `cards/<track>.yml` in learning-lab's style: `q` and `a`, habits and traps
  rather than things you can look up.
- A pattern folder holds `pattern.toml` (id, title, summary, notes, dependencies,
  dev_dependencies, and one `[[file]]` per template) and `.tmpl` files. Templates use
  `${package}`, `${name}`, `${python}`, `${year}` and `${author}`; anything else, such as
  GitHub's `${{ }}`, is left alone. Every code pattern ships with tests that pass once added;
  a content test adds them to a scratch project and runs them. `add` never overwrites a file.

## Code rules

- Python 3.12 or later, type hints, standard library first. Explain any new dependency in
  the commit message.
- Never write into AppData. User data lives in `PYASSIST_HOME` (default `%USERPROFILE%\.pyassist`).
- A command that would change a user's files shows the change and asks first.
