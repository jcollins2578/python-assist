"""Exercise py-04: count, index and compare. A reference solution."""


def count_by_zone(records: list[dict]) -> dict[str, int]:
    """How many records each zoning code has."""
    counts: dict[str, int] = {}
    for record in records:
        zone = record["zoning"]
        counts[zone] = counts.get(zone, 0) + 1
    return counts


def index_by_id(records: list[dict]) -> dict[str, dict]:
    """A dictionary from each record's id to the whole record."""
    index: dict[str, dict] = {}
    for record in records:
        index[record["id"]] = record
    return index


def missing_ids(ids_a: list[str], ids_b: list[str]) -> set[str]:
    """The ids in the first list that are not in the second."""
    return set(ids_a) - set(ids_b)


def bounds(points: list[tuple[float, float]]) -> tuple[float, float, float, float]:
    """(min_x, min_y, max_x, max_y) for a list of (x, y) points."""
    min_x, min_y = points[0]
    max_x, max_y = points[0]
    for x, y in points[1:]:
        min_x, max_x = min(min_x, x), max(max_x, x)
        min_y, max_y = min(min_y, y), max(max_y, y)
    return min_x, min_y, max_x, max_y
