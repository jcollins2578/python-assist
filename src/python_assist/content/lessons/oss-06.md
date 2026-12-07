+++
id = "oss-06"
track = "open-source"
title = "Versions and a changelog"
minutes = 35
notebooks = ["dates"]
exercise = "oss-06"
commands = ["uv-version-bump", "git-tag", "git-push-tag"]
+++

A version number is a promise. With **semantic versioning**, MAJOR.MINOR.PATCH, users can
tell from the number alone whether an update is safe: a new PATCH only fixes bugs, a new
MINOR adds features, and a new MAJOR may break what worked. The **changelog** says what
changed, in words people can read.

## Explore

```text
pyassist explore dates
```

- Count the days to a deadline, and read dates written in different ways.

## Try it

In `parcel-tools`:

1. `pyassist add changelog` adds a version module and tests that keep `pyproject.toml` and
   `CHANGELOG.md` in step.
2. `uv version --bump minor --dry-run` shows the next version without changing anything.
3. Bump it for real, run `uv run pytest`, and watch the changelog test fail until you add
   a section for the new version.
4. Write the section, commit, then tag the commit: `git tag -a v0.2.0 -m "Version 0.2.0"`.

## Key ideas

- Before 1.0.0, anything may change; many projects stay at 0.x while the design settles.
- Bump with uv rather than by hand: `uv version --bump patch`, `minor` or `major`.
- A changelog lists changes for people, newest first, grouped by version, with the date:
  `## 0.2.0 (2026-12-07)`. Keep an `Unreleased` section at the top as you work.
- Write each entry for a user: what they can now do, or what no longer goes wrong.
- A git tag marks the commit of each release. `git push origin v0.2.0` sends the tag to
  GitHub, where it becomes the anchor for a release (lesson oss-10).

## Practice

```text
pyassist practice oss-06
```

Parse, bump and compare semantic versions, and see why comparing them as text gets
`1.10.0` wrong.

## Check yourself

1. Which part of the version changes when you fix a bug without changing any feature?
2. Why does `"1.10.0" > "1.9.3"` give the wrong answer?
