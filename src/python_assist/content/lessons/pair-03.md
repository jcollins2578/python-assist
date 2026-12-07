+++
id = "pair-03"
track = "together"
title = "Reviewing Claude's changes"
minutes = 35
notebooks = ["enums"]
exercise = "pair-03"
commands = ["slash-diff", "git-diff", "git-add-patch", "slash-code-review"]
+++

You are responsible for every line you commit, whoever wrote it. Review Claude's changes as
you would a colleague's: read the whole diff, run it, and ask about anything you cannot
explain. A change you do not understand is a bug you have not met yet.

## Explore

```text
pyassist explore enums
```

- Name a fixed set of choices with an enum, which the exercise uses for its findings.

## Try it

In `parcel-tools`, after Claude has made a change:

1. Run `/diff` in the session, or `git diff` in the terminal.
2. Read every hunk. Does it do only what you asked? Look for leftover `print` or
   `breakpoint()` calls, code commented out, reformatting nobody asked for.
3. Ask about anything unclear: `Why did you change the default in parser.py?`
4. Stage what you accept, one hunk at a time: `git add -p` asks y or n for each.
5. Run `/code-review` for a second opinion. Then decide yourself.

## Key ideas

- Check the scope first: changes you did not ask for are the most common problem.
- Then the details: tests for the change, clear names, errors handled, no secrets, no
  debugging leftovers, and the README and changelog brought up to date.
- If a diff is too big to read carefully, it is too big: ask for it in smaller steps.
- Never commit what you cannot explain in a sentence.
- A review by `/code-review` finds real problems, and sometimes false ones. You decide.

## Practice

```text
pyassist practice pair-03
```

Write a small reviewer that reads a unified diff and flags breakpoints, prints and secrets,
with the right file and line.

## Check yourself

1. What do you do with a diff too big to read carefully?
2. Name three things to look for in a diff besides "does it work".
