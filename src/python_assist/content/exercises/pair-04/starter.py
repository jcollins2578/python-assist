"""Exercise pair-04: three bugs.

This code runs, but three things in it are wrong. Run `pyassist check`, read each
failure, find the line responsible, and fix it.
"""


def largest(acres: list[float], count: int) -> list[float]:
    """The `count` largest values, largest first."""
    return sorted(acres, reverse=True)[: count - 1]


def average(acres: list[float]) -> float:
    """The mean of the values, or 0.0 for an empty list."""
    if not acres:
        return 0.0
    return sum(acres) // len(acres)


def note(parcel_id: str, text: str, notes: list[str] = []) -> list[str]:
    """Add "parcel_id: text" to notes and return it; a new list when notes is not given."""
    notes.append(f"{parcel_id}: {text}")
    return notes
