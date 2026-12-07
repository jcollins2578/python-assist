"""Exercise cc-08: read Claude's streamed reply. A reference solution."""

import json


def events(text: str) -> list[dict]:
    """Each line of the stream as a dictionary, skipping lines that are not JSON objects."""
    found = []
    for line in text.splitlines():
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            found.append(value)
    return found


def answer(text: str) -> str:
    """The text blocks of the assistant events, joined with a blank line."""
    parts = []
    for event in events(text):
        if event.get("type") == "assistant":
            for block in event["message"]["content"]:
                if block["type"] == "text":
                    parts.append(block["text"])
    return "\n\n".join(parts)


def tools_used(text: str) -> list[str]:
    """The names of the tools Claude called, in order."""
    names = []
    for event in events(text):
        if event.get("type") == "assistant":
            for block in event["message"]["content"]:
                if block["type"] == "tool_use":
                    names.append(block["name"])
    return names


def cost(text: str) -> float | None:
    """total_cost_usd from the result event, or None when there is none."""
    for event in events(text):
        if event.get("type") == "result":
            return event["total_cost_usd"]
    return None
