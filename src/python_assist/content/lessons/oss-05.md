+++
id = "oss-05"
track = "open-source"
title = "A README and a contributor guide"
minutes = 35
exercise = "oss-05"
+++

The README is your project's front door. In a few seconds a visitor decides whether it does
what they need and whether they can get it running. `CONTRIBUTING.md` and the GitHub
templates then tell the people who want to help exactly how to do it.

## Try it

In `parcel-tools`:

1. `pyassist add readme --dry-run` shows the kit: README, CONTRIBUTING, and the templates
   for issues and pull requests. The README is skipped, because `pyassist new` already
   wrote one.
2. Add it for real: `pyassist add readme`.
3. Rewrite the first sentence of `README.md` so it says what the project does and for whom.
4. Test the Install section the way a stranger would: in a new folder, follow it step by
   step, and fix every step that fails.
5. Ask Claude Code to read the README as a newcomer and list what is unclear. Decide which
   points to fix yourself.

## Key ideas

- Lead with what the project does and for whom, then Install and Use, then Development.
- Show one real example, with its output. Copied commands should work as written, in the
  shell you name.
- Keep the README for users; put the details for contributors in `CONTRIBUTING.md`.
- Issue templates ask the questions you would ask anyway: the steps, what was expected,
  what happened, the versions.
- A pull request template is a checklist: tests, lint, changelog.
- The README goes stale quietly. Check it at every release.

## Practice

```text
pyassist practice oss-05
```

Check a README: list its headings while skipping code, find the sections it is missing, and pull out its first sentence.

## Check yourself

1. What should the first sentence of a README do?
2. Why test the Install steps in a fresh folder rather than your own?
