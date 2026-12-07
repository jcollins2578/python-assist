"""Exercise cc-08: read Claude's streamed reply.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check

Try it on stream.jsonl, the example next to this file, at Python's prompt (uv run python):

    >>> import pathlib, reply
    >>> text = pathlib.Path("stream.jsonl").read_text(encoding="utf-8")
    >>> reply.answer(text)
"""

import json


def events(text: str) -> list[dict]:
    """Each line of the stream as a dictionary, skipping lines that are not JSON objects."""
    raise NotImplementedError("Write events")


def answer(text: str) -> str:
    """The text blocks of the assistant events, joined with a blank line."""
    raise NotImplementedError("Write answer")


def tools_used(text: str) -> list[str]:
    """The names of the tools Claude called, in order."""
    raise NotImplementedError("Write tools_used")


def cost(text: str) -> float | None:
    """total_cost_usd from the result event, or None when there is none."""
    raise NotImplementedError("Write cost")
