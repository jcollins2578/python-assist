"""Exercise pair-04: three bugs. A reference solution, with all three fixed."""


def largest(acres: list[float], count: int) -> list[float]:
    """The `count` largest values, largest first."""
    return sorted(acres, reverse=True)[:count]


def average(acres: list[float]) -> float:
    """The mean of the values, or 0.0 for an empty list."""
    if not acres:
        return 0.0
    return sum(acres) / len(acres)


def note(parcel_id: str, text: str, notes: list[str] | None = None) -> list[str]:
    """Add "parcel_id: text" to notes and return it; a new list when notes is not given."""
    if notes is None:
        notes = []
    notes.append(f"{parcel_id}: {text}")
    return notes
