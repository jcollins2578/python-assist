+++
id = "oss-03"
track = "open-source"
title = "Tests and linting"
minutes = 30
notebooks = ["testing"]
commands = ["pytest-run", "pytest-k", "ruff-check", "ruff-fix", "ruff-format"]
+++

In an open-source project, strangers change your code. Tests tell them, and you, whether a
change broke something; a **linter** catches whole kinds of mistakes before anyone runs the
code; a **formatter** ends arguments about spacing. Together they let you accept help
without fear.

## Try it

In `parcel-tools`:

1. `uv run pytest`: the first test `pyassist new` wrote passes.
2. `pyassist add tests --dry-run` shows what the tests pattern adds; the project already
   has it.
3. Write `import os` at the top of the test file in `tests`, where nothing uses it. Run
   `uv run ruff check .` and read the message; `uv run ruff check --fix .` removes it.
4. Mess up some spacing on purpose and run `uv run ruff format .`.
5. Ask Claude Code to add a function with tests, then run both tools yourself before you
   accept the change.

## Key ideas

- Put tests in `tests/`, one `test_<module>.py` per module, and keep each test about one
  promise of the code.
- Run the tests and the linter before every commit; CI (lesson oss-07) runs them on every
  push as well.
- ruff's rules catch unused imports, undefined names, risky patterns, and code that a newer
  Python writes more simply. Each message names its rule, such as `F401`, so you can look
  it up.
- `ruff check --fix` repairs what is safe to repair; read the change in `git diff`.
- `ruff format` lays out every file the same way, so diffs show real changes only.
- Settings live in `pyproject.toml` under `[tool.ruff]` and `[tool.pytest.ini_options]`.

## Check yourself

1. What does a linter catch that tests might miss?
2. Why run the formatter before you commit rather than after a review?
