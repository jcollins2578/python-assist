"""Exercise cc-09: read a skill file. A reference solution."""

from pathlib import Path

import yaml


def split_front_matter(text: str) -> tuple[dict, str]:
    """(front matter as a dictionary, the instructions after it)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        return {}, text.strip()
    end = lines.index("---", 1)
    front_matter = yaml.safe_load("\n".join(lines[1:end])) or {}
    return front_matter, "\n".join(lines[end + 1 :]).strip()


def problems(text: str) -> list[str]:
    """What is wrong with a SKILL.md, as sentences; [] when nothing is."""
    front_matter, body = split_front_matter(text)
    found = []
    if not front_matter:
        found.append("There is no front matter between --- lines.")
    if not str(front_matter.get("description") or "").strip():
        found.append("The description is missing: it tells Claude when to use the skill.")
    if not body:
        found.append("There are no instructions after the front matter.")
    return found


def command_name(path: str | Path) -> str:
    """The command that runs a skill: its folder's name after a slash."""
    path = Path(path)
    if path.name != "SKILL.md":
        raise ValueError(f"a skill file is named SKILL.md, not {path.name}")
    return f"/{path.parent.name}"
