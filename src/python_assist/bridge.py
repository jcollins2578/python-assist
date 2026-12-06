"""Ask your own Claude Code, in non-interactive mode, with every tool turned off."""

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from python_assist.paths import home

# The whole system prompt for ask. It replaces Claude Code's own, which describes tools that
# this call turns off: with that prompt, the model sometimes wrote a tool call out as text.
TUTOR_RULES = (
    "You are a patient Python tutor in Python Assist. The learner is a beginner on Windows, "
    "with PowerShell and uv. You have no tools here: you cannot open files, run commands or "
    "browse, so work only from the text in the message, and ask for what is missing. Answer "
    "in plain words and briefly: under 200 words unless asked for more. When their code "
    "fails, name the line and the idea that is missing, and give a hint before any full "
    "solution; write a full solution only if they ask for one. Show shell commands for "
    "PowerShell, and run Python through uv (uv run python)."
)
MAX_FILE_CHARS = 20_000


@dataclass(frozen=True)
class Answer:
    """Claude's reply, what it cost (an estimate), or why there is no reply."""

    text: str
    cost_usd: float | None = None
    seconds: float | None = None
    model: str = ""
    error: str = ""

    @property
    def ok(self) -> bool:
        return not self.error


def claude_path() -> str | None:
    return shutil.which("claude")


def command(claude: str, model: str | None = None) -> list[str]:
    """The call: one answer (-p), no tools, no MCP servers, no saved session, the messages
    streamed as JSON lines, and the tutor rules as the whole system prompt."""
    parts = [
        claude,
        "-p",
        "--tools",
        "",
        # With no --mcp-config, this starts no MCP servers: none of their tools either.
        "--strict-mcp-config",
        "--no-session-persistence",
        # Streamed messages rather than one JSON result: with claude 2.1.337 the result's
        # text sometimes came back empty although the answer was written.
        "--output-format",
        "stream-json",
        "--verbose",
        "--system-prompt",
        TUTOR_RULES,
    ]
    if model:
        parts += ["--model", model]
    return parts


def workdir() -> Path:
    """A folder of Python Assist's own, so no project's hooks or MCP servers load."""
    folder = home() / "ask"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def _run(
    cmd: list[str], prompt: str, cwd: Path, timeout: float
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        input=prompt,
        cwd=cwd,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )


def ask(prompt: str, model: str | None = None, timeout: float = 300) -> Answer:
    """Send the prompt through standard input and return Claude's answer."""
    claude = claude_path()
    if claude is None:
        return Answer(text="", error="Claude Code's claude command is not on PATH.")
    try:
        done = _run(command(claude, model), prompt, workdir(), timeout)
    except subprocess.TimeoutExpired:
        return Answer(text="", error=f"No answer after {timeout:.0f} seconds.")
    except OSError as error:
        return Answer(text="", error=f"Could not start claude: {error}")
    text, result = parse_stream(done.stdout)
    if result is None:
        tail = (done.stderr or done.stdout).strip().splitlines()[-5:]
        return Answer(text="", error="Claude Code did not answer:\n" + "\n".join(tail))
    final = str(result.get("result") or "").strip()
    if done.returncode != 0 or result.get("is_error"):
        return Answer(
            text="",
            error=final or text or f"Claude Code stopped with exit code {done.returncode}.",
        )
    text = text or final
    if not text:
        return Answer(text="", error="Claude Code finished without writing an answer. Ask again.")
    duration = result.get("duration_ms")
    return Answer(
        text=text,
        cost_usd=result.get("total_cost_usd"),
        seconds=duration / 1000 if isinstance(duration, int | float) else None,
        model=", ".join(result.get("modelUsage") or {}),
    )


def parse_stream(stdout: str) -> tuple[str, dict[str, Any] | None]:
    """The answer's text, from the streamed assistant messages, and the final result event."""
    texts: list[str] = []
    result: dict[str, Any] | None = None
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "assistant":
            for block in (event.get("message") or {}).get("content") or []:
                if block.get("type") == "text" and str(block.get("text", "")).strip():
                    texts.append(str(block["text"]).strip())
        elif event.get("type") == "result":
            result = event
    return "\n\n".join(texts), result


def usage_line(answer: Answer) -> str:
    """One line on what the answer cost and how long it took."""
    parts = []
    if answer.cost_usd is not None:
        parts.append(
            f"Estimated cost ${answer.cost_usd:.4f} at API prices; on a Claude plan it counts "
            "toward your usage limits instead"
        )
    if answer.seconds is not None:
        parts.append(f"{answer.seconds:.1f} s")
    if answer.model:
        parts.append(answer.model)
    return " | ".join(parts)


def build_prompt(question: str, sections: list[tuple[str, str]]) -> str:
    """The text that goes to Claude: context sections, then the question."""
    lines = ["I am learning Python with Python Assist, a course for beginners.", ""]
    for title, body in sections:
        lines += [f"## {title}", "", body.rstrip(), ""]
    lines += ["## My question", "", question.strip()]
    return "\n".join(lines) + "\n"


def file_section(path: Path, title: str | None = None) -> tuple[str, str]:
    """A file's text as a section, cut short if it is very long."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if len(text) > MAX_FILE_CHARS:
        text = text[:MAX_FILE_CHARS] + "\n# (cut here: the file is longer)"
    fence = "```python" if path.suffix == ".py" else "```"
    return (title or f"My file: {path.name}", f"{fence}\n{text.rstrip()}\n```")
