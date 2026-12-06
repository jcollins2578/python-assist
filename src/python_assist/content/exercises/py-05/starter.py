"""Exercise py-05: one-line transformations.

Replace each `raise NotImplementedError(...)` line with one comprehension, save, then run:

    pyassist check
"""


def squares_of_evens(numbers: list[int]) -> list[int]:
    """The squares of the even numbers, in order."""
    raise NotImplementedError("Write squares_of_evens")


def large_parcel_ids(records: list[dict], threshold: float) -> list[str]:
    """The ids of records with at least `threshold` acres, in their original order."""
    raise NotImplementedError("Write large_parcel_ids")


def acres_by_id(records: list[dict]) -> dict[str, float]:
    """A dictionary from each record's id to its acres."""
    raise NotImplementedError("Write acres_by_id")


def zone_set(records: list[dict]) -> set[str]:
    """The set of zoning codes the records use."""
    raise NotImplementedError("Write zone_set")
