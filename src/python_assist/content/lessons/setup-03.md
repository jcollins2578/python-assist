+++
id = "setup-03"
track = "setup"
title = "git and GitHub"
minutes = 20
commands = [
    "git-init",
    "git-status",
    "git-diff",
    "git-add",
    "git-commit",
    "git-log",
    "git-switch",
    "git-push",
    "git-config-user",
    "gh-auth-status",
    "gh-repo-create",
]
+++

git keeps the history of your project as a series of snapshots called **commits**.
GitHub keeps a copy online, runs your tests for every change (CI), and is where an
open-source project lives.

## The everyday loop

```powershell
git init                          # once per project; uv init does it for you
git status                        # what changed?
git diff                          # the exact lines
git add -A                        # stage everything you changed
git commit -m "Add the parcel loader"
git log --oneline                 # the history, newest first
```

Commit small and often, with a message that says what the change does. Commits are also
your safety net when Claude Code edits files: you can always get back to one.

## Who made this commit?

git records an author name and email on every commit:

```powershell
git config user.name "Your Name"             # this repository only
git config --global user.name "Your Name"    # every repository
```

Set `user.email` the same way. GitHub gives you a private "noreply" address that keeps
your real email out of public history; it appears under Settings > Emails on GitHub.

## Branches

A branch is a separate line of work. Make one before trying something risky:

```powershell
git switch -c try-new-parser      # create a branch and move to it
git switch main                   # back to main
```

## Undo, carefully

```powershell
git restore src/app.py            # throw away uncommitted edits to one file
```

There is no undo for `git restore`: those edits are gone.

## .gitignore

`.gitignore` lists what git should never track: `.venv`, `__pycache__/`, build output and
anything secret. uv writes a sensible one for new projects.

## GitHub

```powershell
gh auth status                                     # which account?
gh repo create hello --private --source . --push   # publish this folder
git push                                           # send new commits
gh repo view --web                                 # open the page
```

Start private, and make a repository public when you are ready for others to see it.

## Try it

1. In your `hello` project, run `git status` and `git log --oneline`.
2. Change `README.md`, look at `git diff`, then commit the change.
3. Make a branch, commit a change on it, and switch back to `main`.
4. Run `gh auth status` to see which account the GitHub CLI uses.
