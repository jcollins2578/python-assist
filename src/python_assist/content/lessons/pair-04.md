+++
id = "pair-04"
track = "together"
title = "Debugging from a traceback"
minutes = 40
notebooks = ["debugging", "logging"]
exercise = "pair-04"
commands = ["python-pdb", "claude-pipe", "slash-rewind"]
+++

When something breaks, "fix it" with no context invites a guess. Make the failure happen
on purpose, read what Python says, narrow it down, and then fix it, with Claude as a
partner who sees exactly what you see: the error, the input, and what you expected.

## Explore

```text
pyassist explore debugging
pyassist explore logging
```

- Find a bad row by halving the input, and read two errors in one traceback.
- See which log messages a level lets through.

## Try it

In `parcel-tools`:

1. Make the failure happen reliably: one command, or better, a failing test.
2. Read the traceback from the bottom. Find the last line that is in your own code.
3. Shrink the input until only the cause is left.
4. Look inside: put `breakpoint()` on a line and run the script, or start it stopped with
   `uv run python -m pdb script.py`. Print values with `p`, step with `n`.
5. Hand Claude the evidence: `uv run pytest | claude -p "Explain the first failure and
   where it starts. Don't fix it yet."`
6. Fix it, and keep the test that failed before and passes now.

## Key ideas

- Reproduce first. A failing test is the best bug report there is.
- Form a guess, test it, and change one thing at a time.
- Give Claude the full traceback, the input that fails, and what you expected. Ask what is
  wrong before asking for a fix.
- Logging shows what happened in code you cannot step through, such as a scheduled job.
- If Claude's fix makes things worse, `/rewind` takes the code back to before it.

## Practice

```text
pyassist practice pair-04
```

The code runs, but three things in it are wrong. Use the checks' failures to find and fix
each one.

## Check yourself

1. What should you give Claude along with "it fails"?
2. Why write the failing test before the fix?
