"""Exercise oss-10: release notes from the changelog.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import re


def versions(text: str) -> list[str]:
    """The versions that have a ## heading, in the order they appear."""
    raise NotImplementedError("Write versions")


def latest(text: str) -> str:
    """The first version with a heading."""
    raise NotImplementedError("Write latest")


def notes(text: str, version: str) -> str:
    """The lines of one version's section, without blank lines at either end."""
    raise NotImplementedError("Write notes")
