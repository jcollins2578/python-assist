"""Checks for exercise cc-08. Each docstring says, in plain words, what is expected."""

import json
from pathlib import Path

from reply import answer, cost, events, tools_used

HERE = Path(__file__).parent


def line(**event) -> str:
    return json.dumps(event)


def assistant(*blocks: dict) -> str:
    return line(type="assistant", message={"role": "assistant", "content": list(blocks)})


SAMPLE = "\n".join(
    [
        line(type="system", subtype="init", tools=["Read", "Bash"]),
        assistant({"type": "thinking", "thinking": ""}),
        assistant({"type": "text", "text": "First part."}),
        assistant({"type": "tool_use", "id": "t1", "name": "Read", "input": {}}),
        "",
        "not json at all",
        "[1, 2, 3]",
        assistant({"type": "tool_use", "id": "t2", "name": "Bash", "input": {}}),
        assistant({"type": "text", "text": "Second part."}),
        line(type="result", subtype="success", total_cost_usd=0.0123, result="Second part."),
    ]
)


def test_events_skips_lines_that_are_not_json_objects():
    """events gives 7 dictionaries: blank lines, plain text and lists are skipped."""
    found = events(SAMPLE)
    assert len(found) == 7
    assert all(isinstance(event, dict) for event in found)
    assert found[0]["type"] == "system"


def test_answer_joins_the_text_blocks():
    """answer gives "First part." and "Second part." with a blank line between them."""
    assert answer(SAMPLE) == "First part.\n\nSecond part."


def test_answer_without_text_is_empty():
    """answer gives "" when no assistant event holds text."""
    assert answer(line(type="result", total_cost_usd=0.1)) == ""


def test_tools_used_in_order():
    """tools_used gives ["Read", "Bash"], in the order Claude called them."""
    assert tools_used(SAMPLE) == ["Read", "Bash"]


def test_cost_comes_from_the_result():
    """cost gives 0.0123 from the result event."""
    assert cost(SAMPLE) == 0.0123


def test_cost_without_a_result_is_none():
    """cost gives None when the stream has no result event."""
    assert cost(assistant({"type": "text", "text": "Cut short."})) is None


def test_the_example_file():
    """On stream.jsonl, answer mentions rich, and tools_used gives ["Read"]."""
    text = (HERE / "stream.jsonl").read_text(encoding="utf-8")
    assert "rich" in answer(text)
    assert tools_used(text) == ["Read"]
