+++
id = "oss-10"
track = "open-source"
title = "Releasing your app"
minutes = 35
exercise = "oss-10"
commands = ["uv-build", "uv-tool-install", "gh-release-create"]
+++

A **release** turns a commit into something people can install and refer to: a version
number, notes on what changed, and the files to install. Everything in this track comes
together here: tests and CI pass, the changelog is current, the version is bumped and
tagged.

## Try it

In `parcel-tools`:

1. `pyassist add packaging` adds `python -m parcel_tools` and tests that the command in
   `pyproject.toml` really exists.
2. Install the command the way a user would: `uv tool install --editable .`, then run
   `parcel-tools` from any folder.
3. `uv build` makes a wheel and a source archive in `dist`.
4. Release: bump the version, write its changelog section, commit, tag, and push the tag
   (lesson oss-06). Then `gh release create v0.2.0 --notes-file notes.md`, with the
   version's changelog section saved as `notes.md`, or use `--generate-notes`.
5. Anyone can now install it from GitHub with
   `uv tool install git+https://github.com/<you>/parcel-tools`.

## Key ideas

- Release from a clean `main` with green CI, never from a branch with changes you have not
  committed.
- The changelog section for the version makes the best release notes: written for users.
- `uv build` makes the files that installers use: a wheel (`.whl`) and a source archive
  (`.tar.gz`).
- `uv tool install` installs a command in its own environment, from PyPI, a folder or a git
  repository.
- Publishing on PyPI, with `uv publish`, makes `uv tool install parcel-tools` work for
  everyone. It cannot be undone for a version, so start with GitHub releases.

## Practice

```text
pyassist practice oss-10
```

Pull a version's notes out of a changelog, ready to become the text of a GitHub release.

## Check yourself

1. In what order do the steps of a release go, from tests to `gh release create`?
2. What does `--editable` change about an installed command?
