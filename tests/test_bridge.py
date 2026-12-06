"""The Claude Code bridge behind ``ask``, ``check --ask`` and ``try --ask``.

No test here starts Claude Code: ``bridge._run`` is replaced by a stand-in.
"""

from __future__ import annotations

import json
import subprocess

from typer.testing import CliRunner

from python_assist import bridge
from python_assist.cli import app

runner = CliRunner()

ANSWER = "Use a **for** loop."


def stream(*texts: str, result: str = "", is_error: bool = False) -> str:
    """What claude -p --output-format stream-json --verbose prints, one JSON event a line."""
    events: list[dict] = [{"type": "system", "subtype": "init", "tools": [], "mcp_servers": []}]
    events.append({"type": "assistant", "message": {"content": [{"type": "thinking"}]}})
    for text in texts:
        events.append(
            {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}
        )
    events.append(
        {
            "type": "result",
            "subtype": "success",
            "is_error": is_error,
            "result": result,
            "total_cost_usd": 0.0117528,
            "duration_ms": 2026,
            "modelUsage": {"claude-opus-5-5": {}},
        }
    )
    return "\n".join(json.dumps(event) for event in events) + "\n"


def fake_claude(monkeypatch, stdout=None, returncode=0, stderr=""):
    """Stand in for claude -p; returns the list of prompts it was sent."""
    sent: list[dict] = []
    reply = stream(ANSWER, result=ANSWER) if stdout is None else stdout

    def run(cmd, prompt, cwd, timeout):
        sent.append({"cmd": cmd, "prompt": prompt, "cwd": cwd})
        return subprocess.CompletedProcess(cmd, returncode, stdout=reply, stderr=stderr)

    monkeypatch.setattr(bridge, "claude_path", lambda: "claude")
    monkeypatch.setattr(bridge, "_run", run)
    return sent


def test_gate_the_call_turns_every_tool_off():
    cmd = bridge.command("claude")
    assert cmd[:2] == ["claude", "-p"]
    assert cmd[cmd.index("--tools") + 1] == ""
    assert "--strict-mcp-config" in cmd
    assert "--mcp-config" not in cmd
    assert "--no-session-persistence" in cmd
    assert cmd[cmd.index("--output-format") + 1] == "stream-json"
    assert "--verbose" in cmd
    assert cmd[cmd.index("--system-prompt") + 1] == bridge.TUTOR_RULES
    assert "--append-system-prompt" not in cmd
    assert "--model" not in cmd
    assert bridge.command("claude", "sonnet")[-2:] == ["--model", "sonnet"]


def test_ask_reads_the_streamed_reply(monkeypatch, isolated_home):
    sent = fake_claude(monkeypatch)
    answer = bridge.ask("What is a loop?")
    assert answer.ok
    assert answer.text == ANSWER
    assert answer.cost_usd == 0.0117528
    assert answer.seconds == 2.026
    assert answer.model == "claude-opus-5-5"
    assert sent[0]["prompt"] == "What is a loop?"
    assert sent[0]["cwd"] == isolated_home / "ask"
    line = bridge.usage_line(answer)
    assert "$0.0118" in line and "2.0 s" in line and "claude-opus-5-5" in line


def test_ask_without_claude_on_path(monkeypatch):
    monkeypatch.setattr(bridge, "claude_path", lambda: None)
    answer = bridge.ask("hello")
    assert not answer.ok
    assert "not on PATH" in answer.error


def test_the_answer_comes_from_the_messages_when_the_result_is_empty(monkeypatch):
    # Seen with claude 2.1.337: the result event's text empty, the answer in the messages.
    fake_claude(monkeypatch, stream("First part.", "Second part.", result=""))
    assert bridge.ask("hello").text == "First part.\n\nSecond part."
    fake_claude(monkeypatch, stream(result="Only in the result."))
    assert bridge.ask("hello").text == "Only in the result."
    fake_claude(monkeypatch, stream(result=""))
    answer = bridge.ask("hello")
    assert not answer.ok
    assert "without writing an answer" in answer.error


def test_ask_reports_what_went_wrong(monkeypatch):
    fake_claude(monkeypatch, stream(result="Not logged in", is_error=True), 1)
    assert bridge.ask("hello").error == "Not logged in"
    fake_claude(monkeypatch, "", 1, stderr="first line\nsomething broke")
    assert "something broke" in bridge.ask("hello").error

    def too_slow(cmd, prompt, cwd, timeout):
        raise subprocess.TimeoutExpired(cmd, timeout)

    monkeypatch.setattr(bridge, "_run", too_slow)
    assert "No answer after 5 seconds" in bridge.ask("hello", timeout=5).error


def test_the_prompt_holds_the_sections_then_the_question(tmp_path):
    code = tmp_path / "units.py"
    code.write_text("x = 1\n", encoding="utf-8")
    prompt = bridge.build_prompt("Why?", [bridge.file_section(code)])
    assert prompt.index("## My file: units.py") < prompt.index("## My question")
    assert "```python\nx = 1\n```" in prompt
    assert prompt.rstrip().endswith("Why?")


def test_long_files_are_cut(tmp_path, monkeypatch):
    monkeypatch.setattr(bridge, "MAX_FILE_CHARS", 100)
    big = tmp_path / "big.txt"
    big.write_text("a" * 500, encoding="utf-8")
    _, body = bridge.file_section(big)
    assert "cut here" in body
    assert len(body) < 200


# The commands ---------------------------------------------------------------------------------


def test_ask_shows_what_it_sends_then_answers(monkeypatch):
    sent = fake_claude(monkeypatch)
    result = runner.invoke(app, ["ask", "what", "is", "a", "loop?"], input="y\n")
    assert result.exit_code == 0, result.output
    assert "What will be sent" in result.output
    assert "what is a loop?" in sent[0]["prompt"]
    assert "Use a" in result.output
    assert "Estimated cost" in result.output


def test_ask_sends_nothing_when_you_say_no(monkeypatch):
    sent = fake_claude(monkeypatch)
    result = runner.invoke(app, ["ask", "hello"], input="n\n")
    assert "Nothing was sent" in result.output
    assert sent == []


def test_ask_print_sends_nothing(monkeypatch):
    sent = fake_claude(monkeypatch)
    result = runner.invoke(app, ["ask", "hello", "--print"])
    assert result.exit_code == 0
    assert "## My question" in result.output
    assert sent == []


def test_ask_without_claude_leaves_the_text_to_paste(monkeypatch):
    monkeypatch.setattr(bridge, "claude_path", lambda: None)
    result = runner.invoke(app, ["ask", "hello"])
    assert result.exit_code == 1
    assert "nothing was sent" in result.output
    assert "hello" in result.output


def test_ask_needs_a_question():
    result = runner.invoke(app, ["ask"])
    assert result.exit_code == 2
    assert "Ask a question" in result.output


def test_ask_exercise_sends_the_task_your_code_and_the_checks(monkeypatch):
    sent = fake_claude(monkeypatch)
    runner.invoke(app, ["practice", "py-01"])
    result = runner.invoke(app, ["ask", "--exercise", "--yes"])
    assert result.exit_code == 0, result.output
    prompt = sent[0]["prompt"]
    for heading in ("## The exercise", "## My code", "## What the checks say", "## My question"):
        assert heading in prompt


def test_check_ask_sends_the_failures(monkeypatch):
    sent = fake_claude(monkeypatch)
    runner.invoke(app, ["practice", "py-01"])
    result = runner.invoke(app, ["check", "--ask"], input="y\n")
    assert result.exit_code == 1
    assert "Which idea am I missing" in sent[0]["prompt"]
    assert "## What the checks say" in sent[0]["prompt"]


def test_try_ask_sends_the_error(monkeypatch, tmp_path):
    sent = fake_claude(monkeypatch)
    script = tmp_path / "broken.py"
    script.write_text("print(undefined_name)\n", encoding="utf-8")
    result = runner.invoke(app, ["try", str(script), "--ask"], input="y\n")
    assert result.exit_code == 1
    assert "NameError" in sent[0]["prompt"]
    assert "print(undefined_name)" in sent[0]["prompt"]


def test_try_ask_skips_a_run_that_worked(monkeypatch, tmp_path):
    sent = fake_claude(monkeypatch)
    script = tmp_path / "fine.py"
    script.write_text("print(1)\n", encoding="utf-8")
    result = runner.invoke(app, ["try", str(script), "--ask"])
    assert result.exit_code == 0
    assert sent == []
    watching = runner.invoke(app, ["try", str(script), "--watch", "--ask"])
    assert watching.exit_code == 2
