+++
id = "pair-05"
track = "together"
title = "Keeping secrets safe"
minutes = 35
notebooks = ["context-managers"]
exercise = "pair-05"
commands = ["git-rm-cached", "slash-permissions", "slash-hooks"]
+++

An API key written into code ends up in git history, in screenshots, and in what you paste
into prompts. Keep secrets in environment variables, out of the repository, and out of what
Claude reads. If one leaks anyway, replace it: deleting it later is not enough.

## Explore

```text
pyassist explore context-managers
```

- Set something up and always tidy up, even when a block fails; the exercise sets
  environment variables too.

## Try it

In `parcel-tools`:

1. Create `.env` with a made-up key: `PARCEL_API_KEY=made-up-1234`. Check that
   `.gitignore` lists `.env` (`pyassist new` adds it) and that `git status` does not show
   the file.
2. Read it in code with `os.environ["PARCEL_API_KEY"]`, and run with the file loaded. This
   checks that the key arrived without printing it:
   `uv run --env-file .env python -c "import os; print('PARCEL_API_KEY' in os.environ)"`.
3. Keep Claude's file tools out of it: in a session, `/permissions`, then add the deny
   rule `Read(./.env)`. Ask Claude to read `.env`: it is refused.
4. Commit an `example.env` with made-up values, so others know which settings exist.
5. If a secret was ever committed: `git rm --cached .env`, commit, and change the secret
   at its source. It is still in the history of every clone.

## Key ideas

- Secrets live in environment variables; `.env` files hold them for development and are
  never committed.
- Anything you paste into a prompt leaves your computer. Paste the error, not the key.
- Deny rules stop Claude's file tools from reading a file; the hook from lesson cc-10 stops
  edits. Use both for files that hold secrets.
- A leaked key must be revoked and replaced. Rewriting git history does not reach the
  copies others already have.
- Log a masked form at most: `****1234`.

## Practice

```text
pyassist practice pair-05
```

Read a `.env` file, get secrets from the environment with a clear error when one is
missing, and mask and redact them before anything is logged.

## Check yourself

1. A key was committed last month and removed today. Is that enough?
2. Where should a real key live while you develop?
