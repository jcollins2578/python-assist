"""Exercise py-05: one-line transformations. A reference solution."""


def squares_of_evens(numbers: list[int]) -> list[int]:
    """The squares of the even numbers, in order."""
    return [n * n for n in numbers if n % 2 == 0]


def large_parcel_ids(records: list[dict], threshold: float) -> list[str]:
    """The ids of records with at least `threshold` acres, in their original order."""
    return [record["id"] for record in records if record["acres"] >= threshold]


def acres_by_id(records: list[dict]) -> dict[str, float]:
    """A dictionary from each record's id to its acres."""
    return {record["id"]: record["acres"] for record in records}


def zone_set(records: list[dict]) -> set[str]:
    """The set of zoning codes the records use."""
    return {record["zoning"] for record in records}
