+++
id = "pair-01"
track = "together"
title = "Plan before you build"
minutes = 35
notebooks = ["generators"]
exercise = "pair-01"
commands = ["slash-plan", "key-shift-tab", "claude-permission-mode"]
+++

The most expensive mistake is building the wrong thing well. A plan is cheap to change;
code is not. So for anything bigger than a few lines, have Claude Code read the code and
propose a plan first, agree on it with Claude, and say up front how you will both know it
is done.

## Explore

```text
pyassist explore generators
```

- Take values one at a time from an endless generator, which the exercise uses.

## Try it

In `parcel-tools`, the project from Track 3:

1. Start in plan mode: `claude --permission-mode plan`, or press `Shift+Tab` in a session.
2. Ask for a feature together with its finish line: `Plan a --hectares option for the
   report. Done means: a test shows 1 acre as 0.4047 hectares, --help lists the option,
   and the README has an example.`
3. Read the plan. Does it touch only what it needs to? What could go wrong? Ask, and ask
   for changes, before anything is edited.
4. Ask Claude to save the plan as a checklist in `docs/plan-hectares.md`, then approve it.
5. As the work goes on, tick the items; at the end, check each part of "done" yourself.

## Key ideas

- Plan mode lets Claude read and propose, but change nothing until you approve.
- State "done" as checks you can run: a test, an output, a page that shows the change.
- Ask what could go wrong, and what else the change touches, while it is still a plan.
- Small steps: each item should be small enough to review in one sitting.
- Keep plans in the repository, as Markdown checklists, like Python Assist's `docs`
  checklists. They become the history of why things were built.

## Practice

```text
pyassist practice pair-01
```

Read a Markdown plan with a generator: list its tasks, count progress, and find the next
thing to do.

## Check yourself

1. Why agree on the plan before any code changes?
2. What makes a good definition of "done" for a task?
