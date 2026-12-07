+++
id = "oss-08"
track = "open-source"
title = "Issues, branches and pull requests"
minutes = 35
notebooks = ["regex"]
exercise = "oss-08"
commands = ["gh-issue-create", "git-switch", "git-commit", "git-push", "gh-pr-create"]
+++

Changes to a shared project follow a path: an **issue** says what should change and why, a
**branch** holds the work, and a **pull request** proposes it, runs CI on it, and collects
review before it joins `main`. Working this way on your own projects too keeps `main`
always working, and gives every change a written reason.

## Explore

```text
pyassist explore regex
```

- Pull ids, versions and dates out of text with patterns, a skill for checking messages
  and logs.

## Try it

In `parcel-tools`, on GitHub from lesson oss-07:

1. Open an issue: `gh issue create --title "Show areas in hectares" --body "Add a
   --hectares option to the report."` Note its number.
2. Make a branch for it: `git switch -c hectares-option`.
3. Make the change with Claude Code, in small commits with clear messages.
4. Push the branch: `git push -u origin hectares-option`.
5. Open a pull request: `gh pr create --fill`, then add `Fixes #1` (your issue's number) to
   its description so merging closes the issue.
6. Watch CI run on it, review the diff yourself, then merge it on GitHub.

## Key ideas

- One branch per change, named for the change. `main` only ever receives finished work.
- A commit message has a short subject in the imperative, such as "Add a hectares option",
  then a blank line, then why, if it is not obvious.
- Small pull requests get better reviews. Split big ones.
- Review even your own pull requests: read the whole diff on GitHub, or ask Claude Code
  for a `/code-review` first.
- Writing `Fixes #12` in a pull request links it to the issue, and closes the issue when
  the pull request is merged.

## Practice

```text
pyassist practice oss-08
```

Check commit messages for the common problems: a long subject, a trailing period, a missing
blank line.

## Check yourself

1. Why make a branch even when you work alone?
2. What three parts does a good commit message have?
