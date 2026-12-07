"""Exercise oss-06: semantic versions. A reference solution."""


def parse(version: str) -> tuple[int, int, int]:
    """The three numbers of a version such as "1.4.2" or "v1.4.2"."""
    parts = version.removeprefix("v").split(".")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        raise ValueError(f"not a MAJOR.MINOR.PATCH version: {version!r}")
    major, minor, patch = (int(part) for part in parts)
    return major, minor, patch


def bump(version: str, part: str) -> str:
    """The next version for part: "major", "minor" or "patch"."""
    major, minor, patch = parse(version)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"part must be major, minor or patch, not {part!r}")


def newest(versions: list[str]) -> str:
    """The highest version in the list, comparing the numbers."""
    return max(versions, key=parse)
