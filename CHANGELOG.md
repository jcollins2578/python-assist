# Changelog

All notable changes to Python Assist. Versions follow [semantic versioning](https://semver.org/).

## 0.3.0 (2026-12-06)

Build.

- `pyassist new <name>`: creates a project with `uv init --package`, then adds a license,
  README, CLAUDE.md, changelog, `.gitattributes`, a first test and a CI workflow, adds pytest
  and ruff, runs the tests, and commits when git knows your name. Each command is printed as
  it runs.
- `pyassist add <pattern>`: shows every file a pattern would write, asks, writes only new
  files (never overwriting one), adds the packages it needs with uv, and explains how to use it.
- Six patterns: `license`, `ci`, `tests`, `logging`, `settings` and `cli`.
- `pyassist patterns --new <id>`: starts your own pattern from a working skeleton in your
  data folder; `pyassist add` finds it next to the built-in ones.
- `pyassist doctor` now names `pyassist add license`, `add ci` and `add tests` as fixes.

## 0.2.0 (2026-12-06)

The practice loop.

- `pyassist practice`: sets up an exercise in your workspace and shows the task.
- `pyassist check`: runs the exercise's checks in a separate process, lists each check in
  plain words, explains errors once each, and stops code that runs too long. Passing every
  check marks the lesson as finished.
- `pyassist hint`: hints one at a time, remembered between runs.
- `pyassist try file.py --watch`: runs a script, inside its uv project when it has one, and
  again on every save; explains the error when it fails.
- `pyassist cards`: exports 40 review cards (Track 0 and the first half of Track 1) as an
  Anki package, in the style of learning-lab's decks; re-importing updates cards in place.
- `pyassist status`: lessons finished, exercises passed, and where your files are.
- Track 1, lessons py-01 to py-06, each with a concept notebook and a checked exercise.
- New runtime dependencies: pytest, watchfiles, genanki and PyYAML.

## 0.1.0 (2026-12-06)

- `pyassist how`: ranked look-up of 95 Claude Code, Python, uv, git, GitHub CLI and
  PowerShell commands.
- `pyassist learn`: Track 0 (Setup), four lessons, with progress saved locally.
- `pyassist explore`: ten concept notebooks that open live in marimo and run on open.
- `pyassist doctor`: checks a project for what an open-source Python project needs.
- `pyassist` with no arguments opens a menu.
