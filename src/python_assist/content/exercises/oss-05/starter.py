"""Exercise oss-05: check a README.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import re


def headings(markdown: str) -> list[tuple[int, str]]:
    """(level, text) for each heading outside code blocks, in order."""
    raise NotImplementedError("Write headings")


def missing_sections(markdown: str, required=("Install", "Use", "License")) -> list[str]:
    """The required sections with no level-2 heading."""
    raise NotImplementedError("Write missing_sections")


def first_sentence(markdown: str) -> str:
    """The start of the first line of ordinary text, up to its first full stop."""
    raise NotImplementedError("Write first_sentence")
