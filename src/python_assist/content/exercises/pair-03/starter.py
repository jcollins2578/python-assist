"""Exercise pair-03: review a diff.

Add the three members to Problem, replace each `raise NotImplementedError(...)` line
with your own code, save, then run:

    pyassist check
"""

import re
from enum import StrEnum


class Problem(StrEnum):
    """The problems the reviewer reports. Add the three members here."""


def added_lines(diff: str) -> list[tuple[str, int, str]]:
    """(path, line number in the new file, text) for every added line."""
    raise NotImplementedError("Write added_lines")


def review(diff: str) -> list[str]:
    """Each problem in the added lines, written as path:line: problem."""
    raise NotImplementedError("Write review")
