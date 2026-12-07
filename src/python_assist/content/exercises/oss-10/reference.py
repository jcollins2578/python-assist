"""Exercise oss-10: release notes from the changelog. A reference solution."""

import re

VERSION = re.compile(r"\d+\.\d+\.\d+")


def versions(text: str) -> list[str]:
    """The versions that have a ## heading, in the order they appear."""
    found = []
    for line in text.splitlines():
        if line.startswith("## "):
            match = VERSION.search(line)
            if match:
                found.append(match.group(0))
    return found


def latest(text: str) -> str:
    """The first version with a heading."""
    return versions(text)[0]


def notes(text: str, version: str) -> str:
    """The lines of one version's section, without blank lines at either end."""
    collected: list[str] = []
    inside = False
    found = False
    for line in text.splitlines():
        if line.startswith("## "):
            if inside:
                break
            match = VERSION.search(line)
            inside = found = match is not None and match.group(0) == version
            continue
        if inside:
            collected.append(line)
    if not found:
        raise ValueError(f"no section for {version}")
    return "\n".join(collected).strip()
