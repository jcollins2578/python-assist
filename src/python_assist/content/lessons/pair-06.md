+++
id = "pair-06"
track = "together"
title = "Changing code you did not write"
minutes = 40
notebooks = ["type-hints"]
exercise = "pair-06"
commands = ["key-mention-file", "claude-worktree", "pytest-run"]
+++

Most programming is changing code that already exists: a library, a colleague's script,
your own work from a year ago. Understand it first, pin down what it does with tests, then
change it in small steps, keeping it working at every step. This is where Claude Code helps
most, and where checking its work matters most.

## Explore

```text
pyassist explore type-hints
```

- Read and write type hints, which record what you learn about the code as you go.

## Try it

Pick a project you know less well: an open-source package you use, or an old script of
your own.

1. Start in plan mode and ask for a map: `How is this project organized? Name the entry
   points, the main modules, and where the parcel data is read. Don't change anything.`
2. Check the map against the code: open two of the files it names with `@`.
3. Before changing a function, write **characterization tests**: tests that record what it
   does today, right or wrong.
4. Refactor in small steps, running the tests after each one. Try a risky idea in a
   separate working copy: `claude -w try-refactor`.
5. Add type hints as you go: they write down what you learned.

## Key ideas

- Read before you write. Ask Claude to explain, then verify in the code yourself.
- Characterization tests protect behaviour you do not understand yet.
- A refactor keeps behaviour the same; change behaviour in a separate step, with its own
  tests.
- One change at a time, with the tests green after each.
- A git worktree lets you experiment without touching your working copy.

## Practice

```text
pyassist practice pair-06
```

Rewrite hard-to-read fee code as clear code with named numbers and type hints. The checks
compare your version with the original on many inputs.

## Check yourself

1. What is a characterization test?
2. Why keep refactoring and changing behaviour in separate steps?
