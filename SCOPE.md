# Python Assist: scope

Copied from the Claude Doc "Python Assist — scope"
(<https://claude.ai/artifact/Y4qNXZns4MjDvNxUuRQcvh>) on 6 December 2026. The doc's two
diagrams appear here as a list (architecture, section 5) and a table (plan, section 7).

**Status:** on 6 December 2026 the build was approved with the recommended answer to every
decision in section 8. v0.1 to v0.4 were finished that day (checklists in `docs/`), and so
was part 1 of v0.5, the full curriculum: Tracks 1 and 2. Part 2, Track 3 and the remaining
build patterns, followed on 7 December, and so did part 3 (Track 4, so all 42 lessons are
written, 36 notebooks and `pyassist concepts`) and part 4, the GIS pack (D6). v0.5's content
is complete; its gate still needs you to finish Tracks 0 to 2. v1.0 was prepared the same
day, with v0.5's content in it, and released on 21 December 2026 as 1.0.0, the first public
version (`docs/v1.0-checklist.md`). D1, the capstone app, was chosen the same day:
`econbase`, which shows which industries a US county specializes in (`docs/capstone.md`).

## 1. Summary

Python Assist is a local, open-source Python app that teaches Python and Claude Code, lets you
try each concept live, and turns what works into new projects. It has four modes:

- **Learn**: short lessons in a set order, with exercises it checks for you.
- **Explore**: each Python concept opens as a live notebook; change the code and the results
  update at once.
- **Build**: starts new open-source-ready projects, adds tested code patterns to them, and lists
  what is still missing.
- **Look up**: answers "what's the command for…?" for Claude Code, Python, uv, git and
  PowerShell, with examples that run on this machine.

**Recommendation.** Build it as a small command-line app that reuses open-source tools instead
of rebuilding them. Live notebooks run on marimo, uv handles Python and new projects, and pytest
checks exercises. Optional explanations come from your own Claude Code (`claude -p`), so no API
key is needed.

The app is also your first open-source project: Claude builds the core, and you write later
features yourself as practice.

**Size.** A first usable version (v0.1) takes about 2 Claude Code working sessions. The full
curriculum and a public GitHub release add roughly 7–10 more, paced with your learning. These
are estimates; the plan below breaks them down.

## 2. Starting point on this workstation

Claude Code, git, GitHub and VS Code are ready. Python needs one firm rule, because three
different interpreters answer on this PC. Checked on 6 December 2026:

| Item | Found | What it means |
| --- | --- | --- |
| Claude Code in the terminal | 2.1.152, in `%USERPROFILE%\.local\bin` | Older than the current docs, which describe behaviour up to 2.1.302. Run `claude update` first. |
| `python` and `python3` on PATH | Inkscape's Python, and QGIS 3.40's Python 3.12; no `py` launcher | Never use these for projects. A beginner typing `python` gets Inkscape's copy. |
| uv | 0.11.29 (the current release is 0.13.13), with its own CPython 3.12.11 | The rule: every project runs through uv (`uv init`, `uv add`, `uv run`). Update uv during setup. |
| git and GitHub CLI | git 2.51.0; gh 2.98.0, signed in with repo and workflow scopes | Ready to create repositories and run CI. |
| Editor and terminal | VS Code with the Python extension; Windows PowerShell 5.1; Windows Terminal | Enough. PowerShell 7 is optional. |
| PowerShell script policy | None set, so Windows' default (Restricted) applies in your own windows | A venv's `Activate.ps1` will fail; `uv run` needs no activation. |
| Claude app sandbox | Programs started from Claude's terminal can write `%APPDATA%` into a private copy that your own terminals never see. uv keeps its Pythons and tools in `%APPDATA%\uv`. | Install Pythons and uv tools from your own terminal, or move uv's folders out of AppData. Keep Python Assist's progress in `%USERPROFILE%\.pyassist`. |

uv puts tool commands in the same `.local\bin` folder, which is already on PATH, so
`uv tool install` makes `pyassist` a command in every terminal. Each project keeps its packages
in its own environment, so nothing needs a system-wide install.

**Done during setup (6 December 2026):** Claude Code updated to 2.1.337. Python 3.14.6 installed
through uv into `%USERPROFILE%\.local\share\uv\python`, outside AppData; a test showed that both
Roaming and Local AppData writes from Claude's shell are redirected. uv itself was not updated,
because its `pip --user` install lives in AppData.

## 3. What it does

Python Assist is one command, `pyassist`, with four modes and a few helpers. Run it with no
arguments for a menu of the same choices.

| Mode | You type | What happens |
| --- | --- | --- |
| Look up | `pyassist how "pick up where I left off"` | Ranked commands for Claude Code, Python, uv, git and PowerShell, each with a working example and a link to the official page |
| Learn | `pyassist learn` | Opens the next lesson in your path and records it as done when its checks pass |
| Learn | `pyassist check`, `pyassist hint` | Runs the exercise's tests on your code and explains failures in plain words; hints come one at a time |
| Explore | `pyassist explore comprehensions` | Opens the concept as a live notebook in the browser; edit code or move a slider and results update at once |
| Explore | `pyassist try demo.py --watch` | Re-runs a script each time you save it in VS Code, and explains common errors |
| Explore | `pyassist concepts lib\labdcf.py` | Lists the Python concepts a real file uses, with a link to each concept's notebook |
| Build | `pyassist new my-app` | Creates an open-source-ready project (uv, git, tests, license, CI, CLAUDE.md), printing each command as it runs |
| Build | `pyassist add logging` | Adds a tested code pattern to the current project, shows the change, and asks before writing |
| Build | `pyassist doctor` | Checks a project and lists each gap with the command or lesson that fixes it |
| Ask | `pyassist ask "why does this import fail?"` | Sends your question and the lesson's context to your own Claude Code with its tools off, so it can only answer |
| Upkeep | `pyassist sync`, `pyassist cards` | Flags Claude Code commands that changed after an update; exports review cards to Anki |

Two examples of what you would see:

```text
PS D:\Local\C> pyassist how "pick up where I left off"

  claude -c     Continue the most recent conversation in this folder
  claude -r     Pick an earlier conversation from a list, or give its ID
  /resume       The same list, from inside a session
  Desktop app   Reopen the session from the sidebar

  Lesson cc-03: sessions, from start to resume
```

```text
PS D:\Local\C\my-app> pyassist doctor

  ok    Python 3.14.6 from uv (not Inkscape's or QGIS's)
  ok    git repository, 4 commits
  ok    tests: 6 passed (uv run pytest)
  fix   no LICENSE file     ->  pyassist add license
  fix   no CI workflow      ->  pyassist add ci
  tip   no CLAUDE.md        ->  run /init inside Claude Code

  3 to do. Lesson oss-04 explains licenses.
```

Out of scope:

- A replacement for Claude Code, VS Code or a course website.
- Accounts, servers or telemetry: nothing leaves the PC unless you run `ask` or `sync`.
- macOS and Linux at first; the code stays portable so contributors can add them.
- Copies of Anthropic's or Python's documentation: all text is original and links to its source.
- GPU work of any kind.

## 4. What it teaches and lets you explore

The planned content is 42 lessons in five tracks plus a capstone, about 60 concept notebooks,
30 checked exercises, 12 build patterns and 120 command entries. Each lesson follows the same
loop as the learning-lab units, with one added step: using the idea in a real project with
Claude Code.

1. Read a short explanation in a live notebook and run its examples.
2. Change the examples and watch the results update; each notebook ends with "try this" prompts.
3. Write the exercise in VS Code; `pyassist check` runs its tests.
4. Use the idea in a real project with Claude Code set to its built-in Learning output style,
   which leaves `TODO(human)` parts for you to write. Then review the change.
5. Review the lesson's cards in Anki over the following weeks.

### Learning tracks

| Track | Lessons | Afterwards you can |
| --- | --- | --- |
| 0. Setup | 4 | Move around PowerShell, run Python through uv, use git and GitHub, update and sign in to Claude Code |
| 1. Python foundations | 12 | Write scripts with strings, lists, dicts, loops, functions, files, errors, classes and tests |
| 2. Claude Code | 10 | Start, continue and resume sessions; use plan mode and permission modes, CLAUDE.md, `/rewind`, headless `claude -p`, skills, hooks and MCP servers |
| 3. Building an open-source app | 10 | Lay out a package, add tests and linting, write a README, choose a license, version releases, run CI and publish on GitHub |
| 4. Python with Claude Code | 6 | Plan before building, write tests first, review Claude's changes, debug from a traceback, keep secrets out of prompts and repositories |
| Capstone | — | Build your chosen open-source app, from `pyassist new` to a v0.1.0 release on GitHub |

### Concept notebooks

| Group | Concepts |
| --- | --- |
| Basics | variables and types, strings and f-strings, lists, dicts, sets, tuples, slicing, comprehensions, loops, functions |
| Program structure | modules and imports, packages, `if __name__ == "__main__"`, virtual environments, `pyproject.toml` |
| Data handling | files and `pathlib`, JSON, CSV, SQLite, dates and times, regular expressions |
| Reliable code | exceptions and tracebacks, logging, type hints, dataclasses, enums, pytest, debugging |
| Intermediate | classes and composition, iterators and generators, decorators, context managers, closures |
| Applications | command-line tools, HTTP requests, a small web API, a terminal or desktop interface, async code, subprocesses |

### Build patterns

Each pattern adds working, tested code to a project and links to the lesson that explains it:
logging, a settings file, a command-line interface, SQLite storage, an HTTP client with
retries, CSV and Excel input and output, tests for a module, a license and README kit, a CI
workflow, versioning with a changelog, and packaging for `uv tool install`.

### Domain packs

Optional packs, added after the core, apply the same concepts to your own work:

- **GIS:** shapely, pyproj and GeoPackages, then PyQGIS on QGIS's own Python 3.12 and a plugin
  skeleton. Ties to building-massing, isofuel and osm-studio.
- **Data and analysis:** pandas, openpyxl and matplotlib, with learning-lab's `lib` modules as
  real code to read and extend.
- **Audio and MIDI:** read the MPD24's pads, knobs K1–K8 and faders F1–F6 live with mido, and
  inspect samples with soundfile. Ties to Sound Machine and the sample library.

## 5. How it's built

Python Assist is a small Typer command-line app over plain content files, with marimo, uv,
pytest and your own Claude Code doing the heavy lifting. Expect roughly 2,000 lines of engine
code plus the content (an estimate).

How the parts connect (the doc's architecture diagram):

- You run `pyassist` (Typer + Rich) in Windows Terminal or the Terminal panel in Claude.
- It reads the content files: `curriculum.toml`, `commands/*.toml`, `notebooks/*.py`
  (marimo), `exercises/` with tests, `patterns/`, `cards/*.yml`.
- It drives existing tools: marimo (live notebooks in a browser), pytest (checks your
  exercises), uv (Python, projects, packages), the Claude Code CLI (`claude -p` answers `ask`;
  `claude --help` feeds `sync`) and Anki (review cards from `cards.yml`).
- It saves progress to a SQLite file in `%USERPROFILE%\.pyassist`; `new`, `add` and `doctor`
  work in your project folders.

Python Assist owns only the hub and its content. marimo, pytest, uv, Claude Code and Anki stay
separate tools, so what you learn about them carries over to every other project.

### Reused, not rebuilt

| Need | Reused | License | Notes |
| --- | --- | --- | --- |
| Live notebooks for lessons and concepts | [marimo](https://pypi.org/project/marimo/) 0.26.1 | Apache-2.0 | Editing a cell re-runs the cells that depend on it. Notebooks are plain `.py` files and can run as apps. |
| Python versions, environments, new projects | uv 0.11.29, already installed | MIT or Apache-2.0 | `uv init --package`, `uv add`, `uv run`, `uv tool install` |
| Commands and terminal output | [Typer](https://pypi.org/project/typer/) 0.29.3 and [Rich](https://pypi.org/project/rich/) 15.0.0 | MIT | Typer builds commands from type hints, which is itself a lesson |
| Exercise checks | [pytest](https://pypi.org/project/pytest/) 9.2.0 | MIT | Also what your own projects will use |
| Re-run on save | [watchfiles](https://pypi.org/project/watchfiles/) 1.3.0 | MIT | Powers `pyassist try --watch` |
| Review cards | learning-lab's `cards.yml` format and `tools/build_cards.py` | Yours | Same Anki decks you already use |
| Explanations | Claude Code CLI (`claude -p`) | Your plan | No API key; answers count toward your plan's usage |

Considered and not chosen:

- **Jupyter**, which learning-lab uses. It stores notebooks as JSON and keeps hidden state
  between cells. It stays the fallback if marimo's rules get in the way (decision D2).
- **[Exercism's Python track](https://exercism.org/tracks/python)**: free exercises with tests
  and optional mentoring. Linked as extra practice rather than copied.
- **[Thonny](https://thonny.org)**: a beginner IDE that steps through code one line at a time.
  Optional, for watching a program run.
- **Claude Code's Learning output style**: built in, so lessons tell you when to turn it on
  instead of imitating it ([output styles](https://code.claude.com/docs/en/output-styles)).

### Content and data

- `curriculum.toml`: tracks, lessons, prerequisites, and the notebooks and exercise for each
  lesson. The single source of truth, like learning-lab's `units.yml`.
- `commands/*.toml`: one entry per command, with syntax, a PowerShell-ready example, where it
  works (terminal or desktop app), search tags, an official link, and the Claude Code version it
  was checked against.
- `notebooks/*.py`: one marimo notebook per concept, with inline checks in the style of
  learning-lab's `Scorecard`.
- `exercises/<id>/`: a starter file, tests, hints and a reference solution.
- `patterns/<id>/`: the code, its test, and the packages it needs.
- Progress and settings: one SQLite file in `%USERPROFILE%\.pyassist`, outside AppData. The
  `PYASSIST_HOME` variable moves it.

### The Claude Code bridge

`pyassist ask` runs your installed Claude Code in non-interactive mode:

```text
claude -p --tools "" --strict-mcp-config --no-session-persistence --output-format stream-json --verbose --system-prompt "<tutor rules>"
```

- All tools are off, so Claude can only answer: no file edits and no commands.
- `--strict-mcp-config` with no MCP configuration starts no MCP servers, so none of their
  tools load either. Without it, the first test started your QGIS MCP server.
- It runs from Python Assist's own folder, so no project's hooks or MCP servers load.
- Nothing is saved as a session, so your resume list stays clean.
- It uses your normal sign-in. The `--bare` flag is avoided because it requires an API key.
- The tutor rules are the whole system prompt. Appended to Claude Code's own prompt, which
  describes tools this call turns off, the model sometimes wrote a tool call out as text, and
  the JSON result then came back empty (seen with 2.1.337). The rules also tell it that it
  has no tools.
- The answer is read from the streamed messages; the final event carries an estimated cost,
  `total_cost_usd`, shown after each answer.
- If `claude` is missing or signed out, Python Assist prints the prompt for you to paste into
  the desktop app.

### Keeping commands current

Every command entry records the Claude Code version it was checked against. After an update,
`pyassist sync` reads `claude --help` and, with your OK, the
[commands page](https://code.claude.com/docs/en/commands) in Markdown, then lists new, renamed
and missing entries for review. The first sync matters most: the terminal copy was 2.1.152,
while the docs described behaviour up to 2.1.302.

As built in v0.4, `sync` compares both sources with a snapshot of the names they listed when
the entries were checked (`content/claude-code-snapshot.toml`: names only, no text), so it
reports only what changed since. `--docs` is the OK for the web request; `--save` records a
new snapshot after review, in a source checkout only.

### Safety and testing

- `new` and `add` never overwrite a file: they show the change and ask first.
- Exercises run in their own folder with a time limit.
- Network use is limited to `ask`, `sync` and package installs.
- Tests cover the content as well as the code. Every notebook runs top to bottom, every
  reference solution passes and every starter fails, and every command entry has an example, a
  link and a version.
- CI runs the tests on Windows and Linux for each change.

## 6. Making it open source

Publish it as `python-assist`, with code under MIT and lesson text under CC BY 4.0, and keep the
GitHub repository private until v1.0.

| Topic | Plan |
| --- | --- |
| Name | `pyassist` is taken on PyPI by an unrelated 2023 utility (v0.2.4). `python-assist` was free on 6 December 2026, and the command can still be `pyassist`. |
| Trademarks | No "Claude" or "Anthropic" in the name or logo. The description can say "a companion for Claude Code". |
| License | MIT for all code, notebooks included. CC BY 4.0 for lesson text and cards, so others can reuse them with credit (decision D5). |
| Original content | Every explanation is written fresh and links to its official source. Nothing is copied from Anthropic's or Python's documentation. |
| Privacy | No telemetry. Progress stays in `%USERPROFILE%\.pyassist`, and `ask` shows exactly what it will send before it sends it. |
| Repository files | README with install steps and a quick start, LICENSE, CONTRIBUTING (how to add a command, lesson or pattern), CODE_OF_CONDUCT, SECURITY, CHANGELOG and issue templates. |
| Quality gates | ruff, pytest and the content checks run in GitHub Actions on Windows and Linux for every change. |
| Release | Private repository until v1.0. Then public, with a tagged GitHub release, and optionally on PyPI so anyone can run `uv tool install python-assist`. |

Content is the easiest way in for contributors: a new command entry is a few lines of TOML, and
a new concept is one notebook file.

## 7. Plan and effort

A usable v0.1 takes about 2 sessions, and v1.0 follows after about 9 to 12 in total. Each phase
ends at a gate: a check you can run yourself. Sessions are Claude Code working sessions of 1 to
2 hours; all figures are estimates.

| Release | Size | Builds | Gate: done when |
| --- | --- | --- | --- |
| v0.1 Set up, look up, first lessons | about 2 sessions | Update Claude Code and uv; Python 3.14; repo and private GitHub. CLI, menu, 80 checked commands, Track 0, 10 notebooks, doctor | `how` finds `claude -c`, `-r` and `/resume`; `doctor` passes on its own repository |
| v0.2 Practice loop | 1–2 sessions | Exercises with `check` and `hint`, progress, `try --watch`; Anki export; first half of Track 1 | A starter fails, your solution passes, progress survives a restart |
| v0.3 Build | 1–2 sessions | `new` (`uv init --package` plus the open-source kit), `add` with preview; 6 patterns, and you write the seventh yourself | A new demo project passes its tests and CI on GitHub |
| v0.4 Ask and sync | about 1 session | `ask` through `claude -p` with tools off; explain errors; `sync` compares command entries with `claude --help` | `ask` answers without tools; `sync` lists real differences |
| v0.5 Full curriculum | 3–4 sessions, paced | 42 lessons, about 60 notebooks, 30 exercises, 120 commands; first domain pack (D6), timed to your own progress | Content tests pass; you have finished Tracks 0 to 2 |
| v1.0 Public release | about 1 session | README, LICENSE, CONTRIBUTING, CI on Windows and Linux; public repository and a tagged GitHub release | A fresh clone installs with `uv tool install`; CI is green |
| Capstone | — | Your open-source app (D1), from `pyassist new` to a v0.1.0 release on GitHub | — |

Setup is folded into v0.1. From v0.3 on, you write some features yourself as practice, so the
later phases follow your pace.

## 8. Risks and decisions

The biggest risk is Claude Code content going stale. The biggest open choice was which
open-source app you are building toward; it is now `econbase` (D1).

### Risks

| Risk | Mitigation |
| --- | --- |
| Claude Code changes faster than the content | Each entry records the version it was checked against; `pyassist sync` runs after every update; every entry links to its official page |
| The wrong Python gets used (Inkscape's or QGIS's) | uv runs everything; `pyassist doctor` names the interpreter each project uses |
| Installs made from Claude's terminal land in its private AppData copy | Install Pythons and tools from your own terminal, or move uv's folders out of AppData during setup |
| marimo lets each variable be defined in only one cell, which can puzzle early lessons | Lessons are written around the rule; plain scripts with `try --watch` cover the rest; Jupyter is the fallback (D2) |
| Claude writes the code, so you learn less | Exercises are yours alone; the Learning output style hands you design decisions; from v0.3 you build parts of Python Assist yourself |
| The project grows into a course platform | Command line first, no custom web interface; each phase stops at its gate |
| `ask` uses your plan's usage | It runs only when you call it, and shows the estimated cost of each answer |

### Decisions

Approved on 6 December 2026 with the recommendation for each.

| ID | Decision | Recommendation (approved) |
| --- | --- | --- |
| D1 | The capstone: an existing Python project, such as the Building Massing plugin, or a new app | Decide by v0.3; until then, lessons use a small sample app. Chosen on 21 December 2026: a new app, `econbase` (`docs/capstone.md`) |
| D2 | Live notebooks: marimo or Jupyter | marimo, for live updates and plain `.py` files |
| D3 | Python version for lessons and new projects | 3.14.6 through uv; keep 3.12 for QGIS work |
| D4 | Name | `python-assist` on PyPI, with the `pyassist` command |
| D5 | License | MIT for code, CC BY 4.0 for lesson text |
| D6 | First domain pack | GIS, since three of your projects in `D:\Local\C` are QGIS plugins |
| D7 | Where it lives | `D:\Local\C\python-assist`, with this scope saved as its `SCOPE.md`, and a private GitHub repository until v1.0 |

## Sources

Checked on 6 December 2026.

- Claude Code docs: [Commands](https://code.claude.com/docs/en/commands),
  [Output styles](https://code.claude.com/docs/en/output-styles),
  [Run Claude Code programmatically](https://code.claude.com/docs/en/headless),
  [Skills](https://code.claude.com/docs/en/slash-commands)
- PyPI: [marimo](https://pypi.org/project/marimo/), [Typer](https://pypi.org/project/typer/),
  [Rich](https://pypi.org/project/rich/), [pytest](https://pypi.org/project/pytest/),
  [watchfiles](https://pypi.org/project/watchfiles/), [uv](https://pypi.org/project/uv/),
  [pyassist](https://pypi.org/project/pyassist/); `python-assist` returned "not found"
- This PC: `claude --help`, `uv python list`, `uv python dir`, `uv tool dir`, `gh auth status`,
  `code --list-extensions`, and learning-lab's `tools` and `lib` folders
