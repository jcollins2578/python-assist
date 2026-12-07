"""Exercise cc-05: CLAUDE.md imports. A reference solution."""

import re


def imports(text: str) -> list[str]:
    """The @path imports in a CLAUDE.md, in order, skipping any inside code."""
    found = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        found += re.findall(r"(?<!\S)@(\S+)", line)
    return found


def too_long(text: str, limit: int = 200) -> bool:
    """True when the text has more lines than limit."""
    return len(text.splitlines()) > limit
