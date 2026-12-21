+++
id = "oss-01"
track = "open-source"
title = "How a Python project is laid out"
minutes = 40
exercise = "oss-01"
notebooks = ["packages", "pyproject"]
commands = ["uv-init-package", "uv-sync", "uv-run"]
+++

An open-source project is more than its code: it carries instructions for installing it,
tests that prove it works, a license that says what others may do with it, and a history of
what changed. Track 3 walks through each part, using the projects `pyassist new` creates.

Already have an app in mind? Use its name instead of `parcel-tools` throughout, and each
lesson adds one part of it. The plan for one such app, `econbase`, shows how, lesson by
lesson: https://github.com/jcollins2578/python-assist/blob/main/docs/capstone.md

## Explore

```text
pyassist explore packages
pyassist explore pyproject
```

- Build a small package and see which imports work, and why.
- Edit a `pyproject.toml` and watch what each table means.

## Try it

1. Make a project for this track, in your projects folder:
   `pyassist new parcel-tools`, then `cd parcel-tools`.
2. List what it made: `git ls-files` shows every file git tracks, which is everything
   except the environment in `.venv`.
3. Run `uv run parcel-tools`: the command that `[project.scripts]` names.
4. Run `pyassist doctor` to see what the project has and what it still lacks.

## Key ideas

- `pyproject.toml` describes the project: name, version, Python, dependencies, commands.
- `src/<package>/` holds the code. The `src` folder keeps tests honest: they import the
  installed package, as your users will.
- `tests/` holds the tests; `uv run pytest` finds them.
- `uv.lock` records the exact version of every package, so every computer installs the
  same set. Commit it.
- `.venv/` is the project's environment. It is rebuilt from the lock file, so it is never
  committed.
- `README.md`, `LICENSE`, `CHANGELOG.md`, `CLAUDE.md` and `.github/workflows/` are the
  open-source kit: the rest of this track explains each one.

## Practice

```text
pyassist practice oss-01
```

Turn a project's name into the forms packaging tools compare and the package name Python imports, and tell valid names from invalid ones.

## Check yourself

1. Why does the code live in `src/` instead of next to `pyproject.toml`?
2. Which two files must you commit for others to get exactly your dependencies?
