"""Exercise oss-06: semantic versions.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""


def parse(version: str) -> tuple[int, int, int]:
    """The three numbers of a version such as "1.4.2" or "v1.4.2"."""
    raise NotImplementedError("Write parse")


def bump(version: str, part: str) -> str:
    """The next version for part: "major", "minor" or "patch"."""
    raise NotImplementedError("Write bump")


def newest(versions: list[str]) -> str:
    """The highest version in the list, comparing the numbers."""
    raise NotImplementedError("Write newest")
