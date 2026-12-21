# Changelog

All notable changes to Python Assist. Versions follow [semantic versioning](https://semver.org/).

## Unreleased

- `docs/capstone.md` plans a first app of your own to build during Track 3: `econbase`, which
  shows which industries a US county specializes in. Lesson oss-01 points to it.

## 1.0.0 (2026-12-21)

The first public release: v0.5's full curriculum and GIS pack, and what a public repository
needs. In all: 47 lessons (42 in five tracks, 5 in the GIS pack), 33 exercises, 41
notebooks, 13 build patterns, 107 review cards and 124 command entries.

### Getting ready to publish

- Install straight from GitHub with `uv tool install git+https://github.com/jcollins2578/python-assist`,
  or with the `gis` extra for the GIS pack. The README has a quick start, how to update and
  remove it, and what's inside.
- `CONTRIBUTING.md` explains how to add a command entry, lesson, notebook, exercise, review
  cards or a build pattern. `CODE_OF_CONDUCT.md` and `SECURITY.md` ask for private reports
  through GitHub. Issue templates for bugs, content corrections and ideas, and a pull request
  template.
- Lesson oss-10 now makes the practice repository public before saying anyone can install
  it, after checking what its history would show: the email on every commit, and anything
  secret ever committed. Two command entries (`git log --format="%an <%ae>"` and
  `gh repo edit --visibility`) and a review card go with it.
- After the last lesson or exercise, `learn` and `practice` point to what comes next instead
  of promising more.
- Lesson and command examples work on any computer: they use `$HOME` or a relative path
  instead of one computer's folders.
- Development: the version is set in one place, `pyproject.toml`, and tests check it against
  the changelog. CI also installs a fresh clone with `uv tool install` on Windows and runs a
  few commands, and a test checks that the wheel holds every lesson, notebook and exercise.
  The package metadata links the repository, issues and changelog.

### Part 4: the GIS pack

- Lessons gis-01 to gis-05: geometry with shapely, coordinate systems with pyproj,
  GeoPackages and spatial indexes, PyQGIS on QGIS's own Python, and a QGIS plugin you can
  test.
- Three exercises: parcel geometry (acres, setbacks, neighbours along an edge, repairs),
  coordinates (Web Mercator, UTM zones, distances on the ellipsoid, reprojection), and
  reading a GeoPackage by hand with `sqlite3` and shapely.
- Five notebooks: geometry, coordinate systems, GeoJSON, GeoPackages and spatial indexes.
  The GeoPackage notebook builds its file by hand; GDAL's `ogrinfo` and QGIS's
  `qgis_process` both read it.
- A 13th build pattern, `qgis-plugin`: a plugin split into a thin QGIS shell and plain
  logic, with tests that check its metadata, that every file parses as Python 3.12, and
  its logic, all without QGIS.
- `pyassist concepts` now names shapely and pyproj; command entries for `qgis_process` and
  `ogrinfo`; a GIS deck of 11 cards.
- New optional dependencies: the `gis` extra, shapely and pyproj. They are also in the dev
  group, so CI runs the pack's notebooks and exercises.

### Part 3, second half: applications and `pyassist concepts`

- `pyassist concepts <file>`: lists the Python concepts a real file uses, in the order they
  first appear, with their lines, the notebook that explains each, and the first lesson
  that uses it. The file is read with `ast`, Python's own parser, so nothing in it runs.
- Six new notebooks: closures and scope, running other programs, HTTP requests, a small web
  API, async code, and terminal interfaces with Rich. The HTTP and API notebooks start a
  small service on this computer, so they work offline.

### Part 3, first half: Track 4

- Track 4, Python with Claude Code: lessons pair-01 to pair-06 on planning before building,
  tests first, reviewing Claude's changes, debugging from a traceback, keeping secrets safe,
  and changing code you did not write. Each has an exercise that practises the habit on a
  Python idea: a plan read with a generator, a retry decorator written from its tests, a
  diff reviewer with an enum, three planted bugs, secrets from the environment, and a
  refactor checked against the legacy code on many inputs.
- Four more exercises for lessons that had none: CLAUDE.md imports (cc-05), skill files
  (cc-09), project and package names (oss-01), and README sections (oss-05).
- Seven new notebooks: iterators and generators, decorators, context managers, enums,
  debugging, logging and type hints.
- A Track 4 deck of 13 cards, and command entries for `python -m pdb`, `git add -p` and
  `git rm --cached`.
- `pyassist new` now lists `.env` in `.gitignore`, so a file of real keys stays off GitHub.

### Part 2: Track 3 and the build patterns

- Track 3, Building an open-source app: lessons oss-01 to oss-10, in a `parcel-tools`
  project: layout, dependencies, tests and linting, licenses, the README, versions and a
  changelog, CI, issues and pull requests, patterns for data and the web, and releases.
- Six Track 3 exercises: read a `pyproject.toml`, semantic versions, read a CI workflow (and
  the YAML `on` trap), commit messages, a SQLite parcel database, and release notes from a
  changelog.
- Six new build patterns, 12 in all: `sqlite` (a store with plain SQL), `http` (fetching
  with retries, tested against a server inside the tests), `spreadsheets` (CSV, and Excel
  with openpyxl), `changelog` (tests that keep the version and the changelog in step),
  `packaging` (`python -m` and a check that the installed command exists), and `readme` (a
  README, a contributor guide, and GitHub templates for issues and pull requests).
- Pattern templates can use `${version}`, the project's version.
- Eight new notebooks: packages, virtual environments, `pyproject.toml`, JSON, CSV, SQLite,
  dates and times, and regular expressions.
- 15 new review cards, a Track 3 deck, and 10 new command entries for uv, ruff, git and the
  GitHub CLI.
- Development: openpyxl joins the dev group, so CI runs the spreadsheets pattern's tests.

### Part 1: Tracks 1 and 2

- Track 1 has all 12 lessons. py-07 to py-12 add errors and exceptions, files and folders,
  modules and scripts, classes and dataclasses, testing with pytest, and a command-line
  tool, each with a checked exercise.
- In exercise py-11 you write the tests. The checks run them against the real module and
  against four copies with one bug each: good tests pass on the first and fail on every copy.
- Exercises can ship support files (`support` in `exercise.toml`), copied next to your file
  with the checks.
- Track 2, Claude Code: lessons cc-01 to cc-10 in a practice project, from a first session to
  settings, hooks and MCP servers. Two have Python exercises: reading a streamed `claude -p`
  reply (cc-08) and a PreToolUse hook that guards `.env` files and recursive deletes (cc-10).
- Five new notebooks: modules, classes, dataclasses, testing and command-line tools.
- 27 new review cards, including a Track 2 deck.
- 12 new command entries. The Claude Code entries now point at the Track 2 lesson that
  teaches them.
- Fixed: the `claude -p --tools ""` example did not work in Windows PowerShell 5.1, which
  drops an empty argument. It now uses `'""'`, and a content test checks every example.

## 0.4.0 (2026-12-06)

Ask and sync.

- `pyassist ask "<question>"`: shows exactly what it will send and asks, then gets an answer
  from your own Claude Code (`claude -p`) with every tool and MCP server off and no saved
  session, and prints the estimated cost. `--file` and `--exercise` add your code; `--print`
  prints the text to paste instead of sending it, as happens when `claude` is missing.
- `pyassist check --ask` and `pyassist try <file> --ask`: when something fails, send the code
  with the failures or the traceback and ask for a hint rather than the solution.
- `pyassist sync`: compares the Claude Code entries with `claude --help` and, with `--docs`,
  the official commands page, against a snapshot of the names listed when the entries were
  checked (2.1.337, names only). It flags entries whose flag or command is gone, with a guess
  when it looks renamed, and lists what is new or gone. `--save` records a new snapshot after
  review, in a source checkout.
- Menu option 8 asks Claude Code a question.
- Found in live testing: with Claude Code's own system prompt and its tools off, the model
  sometimes wrote a tool call out as text, and `--output-format json` then returned an empty
  result. `ask` now makes the tutor rules the whole system prompt and reads the streamed
  messages.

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
