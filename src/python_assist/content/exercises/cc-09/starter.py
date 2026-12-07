"""Exercise cc-09: read a skill file.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

from pathlib import Path

import yaml


def split_front_matter(text: str) -> tuple[dict, str]:
    """(front matter as a dictionary, the instructions after it)."""
    raise NotImplementedError("Write split_front_matter")


def problems(text: str) -> list[str]:
    """What is wrong with a SKILL.md, as sentences; [] when nothing is."""
    raise NotImplementedError("Write problems")


def command_name(path: str | Path) -> str:
    """The command that runs a skill: its folder's name after a slash."""
    raise NotImplementedError("Write command_name")
