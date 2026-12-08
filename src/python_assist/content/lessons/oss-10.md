+++
id = "oss-10"
track = "open-source"
title = "Releasing your app"
minutes = 35
exercise = "oss-10"
commands = ["uv-build", "uv-tool-install", "gh-release-create", "git-log-authors", "gh-repo-visibility"]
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
5. Your repository is still private (lesson oss-07 made it that way), so only you can install
   from it. Check what its history would show (below), then make it public:
   `gh repo edit --visibility public --accept-visibility-change-consequences`.
6. Anyone can now install it from GitHub with
   `uv tool install git+https://github.com/<you>/parcel-tools`.

## Before you make a repository public

Going public publishes the whole history, not just today's files: every commit, and the name
and email on each one. Look first:

```powershell
git log --format="%an <%ae>" | Sort-Object -Unique   # every name and email in the history
git log -S "sk-" --oneline                            # commits that added or removed "sk-"
```

- If an email you want to keep private shows up, the easy fix is to stop it happening: set
  GitHub's private noreply address (lesson setup-03) before your first commit. Changing
  commits you have already pushed means rewriting history, and GitHub can keep the old
  commits reachable by their hashes. The clean way out is to push the rewritten history to a
  new repository.
- A key or password that was ever committed stays in the history after you delete the file.
  Treat it as leaked: cancel it and make a new one.
- Notes and plans may describe your own computer or other projects. Decide whether you are
  happy to share them.

## Key ideas

- Release from a clean `main` with green CI, never from a branch with changes you have not
  committed.
- Making a repository public publishes all of its history, so check the history first.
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
3. What does a private repository's history show once you make it public, and how do you
   check it first?
