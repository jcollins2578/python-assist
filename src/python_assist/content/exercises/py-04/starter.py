"""Exercise py-04: count, index and compare.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""


def count_by_zone(records: list[dict]) -> dict[str, int]:
    """How many records each zoning code has."""
    raise NotImplementedError("Write count_by_zone")


def index_by_id(records: list[dict]) -> dict[str, dict]:
    """A dictionary from each record's id to the whole record."""
    raise NotImplementedError("Write index_by_id")


def missing_ids(ids_a: list[str], ids_b: list[str]) -> set[str]:
    """The ids in the first list that are not in the second."""
    raise NotImplementedError("Write missing_ids")


def bounds(points: list[tuple[float, float]]) -> tuple[float, float, float, float]:
    """(min_x, min_y, max_x, max_y) for a list of (x, y) points."""
    raise NotImplementedError("Write bounds")
