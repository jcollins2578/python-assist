# Contributing to Python Assist

Thank you for helping. Python Assist is mostly content, so most contributions are a few lines
of TOML or Markdown: a command that is missing or out of date, a lesson that could be clearer,
a new notebook. Code changes are welcome too.

Small, focused pull requests are the easiest to review. For anything bigger than a fix, open an
issue first, so we can agree on the approach before you spend the time.

Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).

## Set up

You need [uv](https://docs.astral.sh/uv/) and git. Python Assist is written on Windows with
PowerShell, and its tests also run on Linux.

```powershell
git clone https://github.com/jcollins2578/python-assist
cd python-assist
uv sync
uv run pytest
```

`uv run pyassist` runs your copy. To make your `pyassist` command run it as well while you
work, install it in editable mode: `uv tool install --editable ".[gis]" --force`.

## Before you push

```powershell
uv run pytest
uv run ruff check .
uv run ruff format .
```

The tests cover the content as well as the code. Every notebook runs from top to bottom, every
exercise's starter fails its checks while its reference solution passes, every command example
works in Windows PowerShell 5.1, and every build pattern's tests pass in a new project. A few
slow tests create real projects with uv and need a network connection; leave them out while you
work with `uv run pytest -m "not slow"`, and let CI run them.

Say what changed in `CHANGELOG.md`, under **Unreleased**, in a line a learner would understand.

## Where things live

Everything a learner sees is in `src/python_assist/content/`. `CLAUDE.md` has the full set of
conventions. It is written for Claude Code, and it is also the most complete description of the
rules for people.

| To change | Edit |
| --- | --- |
| A command entry | `commands/<group>.toml` |
| A lesson | `lessons/<id>.md`, listed in its track in `curriculum.toml` |
| A notebook | `notebooks/<name>.py`, listed in `curriculum.toml` |
| An exercise | `exercises/<id>/` |
| Review cards | `cards/<track>.yml` |
| A build pattern | `patterns/<id>/` |

### A command entry

Each entry is one `[[command]]` table. Every field below is required except `lesson`, and an
entry may add `details` (a longer note) and `aliases`. `tool`, `kind` and `where` take the
values listed at the top of `src/python_assist/content.py`.

```toml
[[command]]
id = "uv-python-list"
tool = "uv"
kind = "command"
syntax = "uv python list"
summary = "List the Python versions uv has installed and the ones it can download"
example = "uv python list --only-installed"
where = ["terminal"]
tags = ["which python versions", "installed pythons", "python versions"]
lesson = "setup-02"
source = "https://docs.astral.sh/uv/reference/cli/"
checked = "0.11.29"
```

- Try the example yourself, and set `checked` to the version of the tool you tried it with.
- `tags` are the words someone might type into `pyassist how`.
- Examples must work in Windows PowerShell 5.1, which drops an empty `""` argument before the
  program sees it: write an empty value as `'""'`.
- A Claude Code entry may use only flags and commands that `pyassist sync` knows about. After a
  Claude Code update, `uv run pyassist sync --docs` lists what changed.

### A lesson

A lesson is Markdown with TOML front matter between `+++` lines:

```toml
+++
id = "py-03"
track = "python"
title = "Lists and loops"
minutes = 35
notebooks = ["lists", "loops"]
exercise = "py-03"
+++
```

Keep lessons short and practical: what the idea is for, a small example, the trap people fall
into, and what to try next. Commands in a lesson are PowerShell.

### A notebook

Notebooks are [marimo](https://marimo.io/) files: plain Python, where each cell is a function.
The easiest way to write one is `uv run marimo edit src/python_assist/content/notebooks/<name>.py`.

- Each global name is defined in exactly one cell. Names that start with `_` stay inside their
  cell.
- The notebook must also run as a plain script, `uv run python <name>.py`; a test checks this.
- The file name must not match a module Python can import: `data_classes.py`, not
  `dataclasses.py`, which would hide the real module.

### An exercise

An exercise folder holds four files:

- `exercise.toml`: the id, title, lesson, module name, the task, and at least two hints.
- `starter.py`: what the learner starts from. It must fail the checks.
- `reference.py`: a solution that passes them.
- `test_exercise.py`: the checks, as pytest tests. Each docstring says in plain words what is
  expected, because the learner sees it when the check fails.

### Review cards

Cards are `q` and `a` pairs in `cards/<track>.yml`. Good cards are about habits and traps,
things worth remembering, rather than facts you could look up in a second.

### A build pattern

Start from `patterns/_skeleton`: `pattern.toml` describes the pattern and lists its files, and
each file is a `.tmpl` template that can use `${package}`, `${name}`, `${version}`, `${python}`,
`${year}` and `${author}`. A code pattern ships with tests, and a content test adds every pattern
to a new project, runs those tests offline and lints them. A pattern that needs a package also
needs it in this repository's dev group.

## Content rules

- Write every explanation in your own words. Never copy from Anthropic's, Python's or anyone
  else's documentation: link the official page in `source` instead.
- Say what something is for before how it works, and show a real example.
- Use plain words, and explain a technical term the first time a lesson uses it.

## Using Claude Code

You are welcome to use Claude Code, or any other assistant, on a contribution; `CLAUDE.md` gives
it the project's rules. You are responsible for what you submit: read every line, and run the
tests yourself.

## License of contributions

By contributing, you agree that your code is released under the MIT license and your lesson
text, command explanations, exercise tasks and hints, and review cards under CC BY 4.0, like
the rest of the project. The README's License section has the details.

## Report a problem

Use the issue templates: **Bug report** when a command fails, and **Content correction** when a
lesson, command entry, notebook, exercise or card is wrong or out of date. Security problems go
through private reporting instead; see [SECURITY.md](SECURITY.md).
