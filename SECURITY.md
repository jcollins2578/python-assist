# Security

## Supported versions

Fixes go into the latest release. Please update before reporting a problem: run the install
command in the README again with `--force`.

## Report a problem privately

Please don't open a public issue for a security problem. Report it privately instead: on the
repository's **Security** tab, choose **Report a vulnerability**
(<https://github.com/jcollins2578/python-assist/security/advisories/new>). Only the maintainer
sees the report.

Include the version (`pyassist --version`), what someone could do with the problem, and the
steps that show it. You'll get an answer as soon as possible, normally within a week.

## What Python Assist does on your computer

Knowing what it is meant to do helps decide what counts as a problem.

- `check`, `try` and the notebooks run Python code on your computer: your exercise code, your
  scripts, and the notebooks' own code. Exercises run in a separate process with a time limit.
  That stops code that runs too long, but it is not a sandbox, so treat exercise and notebook
  files like any other code you run.
- `new` and `add` show every file before they write it, ask first, and never overwrite a file.
  `new` runs uv and git; `add` runs uv to add the packages a pattern needs.
- `ask` runs your own Claude Code (`claude -p`) with every tool and MCP server turned off, so it
  can only answer. It shows you everything it will send before sending it.
- Only `ask` and `sync --docs` go online, apart from the package installs that uv makes when you
  create a project or add a pattern. There is no telemetry.
- Your progress and your copies of the notebooks and exercises are kept in
  `%USERPROFILE%\.pyassist`, or in the folder `PYASSIST_HOME` names.

A problem worth reporting is one where Python Assist does more than this: for example, writing
outside the folders it names, running code you did not ask it to run, or sending anything that
`ask` did not show you first.

Problems in Claude Code, uv, marimo or the other tools Python Assist uses belong with those
projects.
