"""Exercise oss-05: check a README. A reference solution."""

import re


def _text_lines(markdown: str):
    """Each line that is not inside a fenced code block, nor a fence itself."""
    in_code = False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            yield line


def headings(markdown: str) -> list[tuple[int, str]]:
    """(level, text) for each heading outside code blocks, in order."""
    found = []
    for line in _text_lines(markdown):
        match = re.match(r"(#{1,6}) (.+)", line)
        if match:
            found.append((len(match.group(1)), match.group(2).strip()))
    return found


def missing_sections(markdown: str, required=("Install", "Use", "License")) -> list[str]:
    """The required sections with no level-2 heading."""
    present = {text.lower() for level, text in headings(markdown) if level == 2}
    return [name for name in required if name.lower() not in present]


def first_sentence(markdown: str) -> str:
    """The start of the first line of ordinary text, up to its first full stop."""
    for line in _text_lines(markdown):
        text = line.strip()
        if text and not text.startswith("#"):
            stop = text.find(". ")
            return text if stop == -1 else text[: stop + 1]
    return ""
