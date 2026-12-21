+++
id = "setup-04"
track = "setup"
title = "Claude Code from the terminal"
minutes = 20
commands = [
    "claude-start",
    "claude-start-prompt",
    "claude-continue",
    "claude-resume",
    "slash-resume",
    "key-mention-file",
    "key-shell-mode",
    "key-esc",
    "key-shift-tab",
    "slash-plan",
    "slash-rewind",
    "slash-init",
    "slash-context",
    "slash-compact",
    "slash-clear",
    "slash-usage",
    "slash-output-style",
    "claude-print",
    "claude-version",
    "claude-update",
]
+++

Claude Code runs in the terminal as well as in the desktop app. It is the same
assistant; in the terminal you drive it with commands and keys.

## Start, stop, come back

```powershell
cd hello                          # your project from lesson setup-02
claude                            # start a session in this folder
claude "explain this project"     # start with a first request
claude -c                         # continue the most recent conversation here
claude -r                         # choose an earlier conversation from a list
```

Inside a session, `/resume` opens the same list. In the desktop app, click the session in
the sidebar. Press `Ctrl+C` twice on an empty prompt to exit.

## Talking to Claude

- Type a request and press Enter. **Shift+Enter** starts a new line instead.
- **@** mentions a file: `@src/hello/__init__.py what does main do?`
- **!** runs a command yourself and shows Claude the output: `! uv run pytest`
- **Esc** stops Claude mid-turn so you can redirect it.

## Staying in control

Whether Claude asks before editing files or running commands depends on the
**permission mode**. **Shift+Tab** cycles through them:

| Mode | What Claude may do |
| --- | --- |
| Manual | Ask you before edits and commands |
| Accept edits | Edit files without asking; still ask before most commands |
| Plan | Look around and propose a plan; change nothing |

`/plan add a --verbose option` switches to plan mode with a task. When something goes
wrong, `/rewind` (or Esc twice on an empty prompt) rolls the code and the conversation
back to an earlier point. Commit to git as well: git is your complete history.

## Project memory

`/init` writes `CLAUDE.md`, a guide Claude reads at the start of every session in the
folder: how to run the tests, where things live, rules to follow. Keep it short and
current.

## Context and cost

Everything in the conversation takes room in Claude's **context window**.

- `/context` shows how full it is.
- `/compact` summarizes the conversation to free room.
- `/clear` starts fresh; the old conversation stays in `/resume`.
- `/usage` shows what you have used against your plan's limits.

## Learning while you build

The **Learning** output style makes Claude explain its choices and leave small pieces of
code for you to write, marked `TODO(human)`. In the terminal:

```text
/output-style learning
```

In the desktop app, choose the style in Settings > Code.

## Quick questions and staying current

```powershell
claude -p "what does uv sync do?"   # ask once, print the answer, exit
claude --version
claude update
```

## Try it

1. Start `claude` in your `hello` project and ask it to explain `pyproject.toml`.
2. Mention a file with `@`, then run the tests yourself with `! uv run pytest`.
3. Press Shift+Tab until you reach plan mode, ask for a small feature, read the plan,
   then press Esc.
4. Run `/init`, read the `CLAUDE.md` it writes, and commit it.
5. Exit, then come back with `claude -c`.
