+++
id = "oss-07"
track = "open-source"
title = "Continuous integration"
minutes = 30
exercise = "oss-07"
commands = ["gh-run-list", "gh-run-watch"]
+++

**Continuous integration** (CI) runs your checks on a clean computer every time someone
pushes or opens a pull request. It catches what works on your machine only: a file you
forgot to commit, a Windows path that breaks on Linux, a dependency missing from the lock
file. On GitHub, CI is a workflow file in `.github/workflows/`, run by GitHub Actions.

## Try it

In `parcel-tools`:

1. Open `.github/workflows/ci.yml`, which `pyassist new` wrote, and match each part with
   the key ideas below.
2. Put the project on GitHub: `gh repo create parcel-tools --private --source . --push`.
3. `gh run watch` follows the run as it happens; `gh run list` shows earlier runs.
4. Break a test on purpose, push, and read the failure in the run's log. Then fix it and
   push again.

## Key ideas

- `on` names the events that start the workflow, such as `push` and `pull_request`.
- Each job runs on a fresh virtual machine named in `runs-on`. A `matrix` runs the same job
  on several systems or Python versions.
- Steps either `uses` a ready-made action, such as checking out the code, or `run` a
  command.
- `uv sync --locked` fails when `uv.lock` is out of date, which catches a dependency you
  added but did not lock.
- A red run blocks nothing by itself; make it your rule never to merge one.
- Keep CI fast and the same as what you run locally: lint, then tests.

## Practice

```text
pyassist practice oss-07
```

Read a workflow file with PyYAML, and meet a famous YAML trap: the word `on` becomes `True`.

## Check yourself

1. What can CI catch that running the tests on your own computer cannot?
2. What does `uv sync --locked` refuse to do?
