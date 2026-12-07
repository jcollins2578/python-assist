+++
id = "oss-02"
track = "open-source"
title = "Dependencies and environments"
minutes = 35
notebooks = ["environments"]
exercise = "oss-02"
commands = ["uv-add", "uv-add-dev", "uv-remove", "uv-lock", "uv-tree", "uv-sync"]
+++

A **dependency** is someone else's package your project uses. Each one saves you work and
costs you something: it must be installed, kept up to date, and trusted. uv keeps track of
them in `pyproject.toml` and `uv.lock`, and installs them into the project's own
environment.

## Explore

```text
pyassist explore environments
```

- See which Python the notebook runs on, and which `python` your PATH finds instead.
- List what is installed in the environment.

## Try it

In `parcel-tools`:

1. `uv add rich`, then open `pyproject.toml` and `uv.lock` to see what changed.
2. `uv add --dev pytest-cov`: a tool for development only, in `[dependency-groups]`.
3. `uv tree` shows what each package brought along with it.
4. `uv remove pytest-cov` takes it out again, from both files and the environment.

## Key ideas

- `uv add` writes a lower bound such as `rich>=15` into `pyproject.toml`, and pins the
  exact version in `uv.lock`.
- Development tools go in the `dev` group with `uv add --dev`: users of your package do not
  install them.
- `uv sync` makes `.venv` match the lock file exactly; `uv run` does it before every
  command, so you rarely need to.
- `uv lock --upgrade` moves the pins to the newest allowed versions. Do it on purpose,
  run the tests, and commit the new lock file.
- Before adding a package, look at its license, how active it is, and what it pulls in.
  The standard library may already do the job.

## Practice

```text
pyassist practice oss-02
```

Read a `pyproject.toml` with `tomllib`: the name, version, Python, the dependencies' package
names, and the commands it installs.

## Check yourself

1. What is the difference between what `pyproject.toml` and `uv.lock` record?
2. Why does a test tool belong in the dev group?
