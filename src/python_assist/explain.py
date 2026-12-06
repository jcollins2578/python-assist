"""Plain-word explanations for the errors beginners meet most often."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import PureWindowsPath

ADVICE: dict[str, str] = {
    "NameError": "A name is used before anything was assigned to it. Check the spelling, "
    "and that the line that defines it runs first.",
    "TypeError": "A value of the wrong type for the job, such as text plus a number, or a "
    "function called with the wrong number of arguments. Convert the value, or check the call.",
    "ValueError": "The type is right but the value is not, as in float('3.75 acres'). "
    "Clean or check the value first.",
    "KeyError": "The dictionary has no such key. Use .get(key) for a key that may be missing, "
    "or check with: key in mapping.",
    "IndexError": "Nothing at that position. A list of n items has positions 0 to n - 1.",
    "AttributeError": "The value has no attribute or method with that name. Check the spelling, "
    "and what type the value really is.",
    "ZeroDivisionError": "Division by zero. Check the number you divide by before dividing.",
    "ModuleNotFoundError": "Python cannot find that package in this environment. Add it with "
    "uv add <name>, and run your code with uv run.",
    "ImportError": "The import names something the module does not have. Check the spelling.",
    "SyntaxError": "Python could not read the line. Look for a missing bracket, quote or colon "
    "where it points, or just before it.",
    "IndentationError": "The indentation does not line up. Use four spaces per level, and line "
    "up the lines that belong to the same block.",
    "TabError": "Tabs and spaces are mixed. Use spaces only.",
    "FileNotFoundError": "No file at that path. Check the name, and which folder the program "
    "runs from.",
    "PermissionError": "Windows refused access, often because another program has the file open.",
    "UnicodeDecodeError": "The file is not in the encoding Python assumed. Open it with "
    "encoding='utf-8'.",
    "RecursionError": "A function kept calling itself without stopping. Check the case that "
    "should end it.",
    "AssertionError": "An assert found something false. The lines after it show what was "
    "expected and what came back.",
    "NotImplementedError": "This part is still a placeholder. Replace the raise "
    "NotImplementedError line with your own code.",
}
FALLBACK = (
    "Read the last line of the traceback: it names the problem. The File lines above it "
    "show where it happened."
)

_ERROR_LINE = re.compile(
    r"^(?P<error>(?:[A-Za-z_]\w*\.)*[A-Za-z_]\w*(?:Error|Exception|Exit|Interrupt))"
    r"(?::\s*(?P<message>.*))?$"
)
_LOCATION = re.compile(r'File "(?P<file>[^"]+)", line (?P<line>\d+)')
_PYTEST_MARK = re.compile(r"^E\s+")


@dataclass(frozen=True)
class Explanation:
    """An error found in a traceback, where it happened, and what it usually means."""

    error: str
    message: str
    location: str
    advice: str


def explain(text: str) -> Explanation | None:
    """Find the error in a traceback (plain or as pytest shows it) and explain it."""
    lines = [_PYTEST_MARK.sub("", line.strip()) for line in text.strip().splitlines()]
    for index in range(len(lines) - 1, -1, -1):
        match = _ERROR_LINE.match(lines[index])
        if not match:
            continue
        name = match["error"].rsplit(".", 1)[-1]
        location = ""
        for earlier in reversed(lines[:index]):
            found = _LOCATION.search(earlier)
            if found:
                # PureWindowsPath splits on both / and \, so this works for a traceback from
                # any system, on any system.
                location = f"{PureWindowsPath(found['file']).name}, line {found['line']}"
                break
        return Explanation(
            error=name,
            message=(match["message"] or "").strip(),
            location=location,
            advice=ADVICE.get(name, FALLBACK),
        )
    return None
