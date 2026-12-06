"""Exercise py-03: lists of parcel sizes. A reference solution."""


def total_acres(sizes: list[float]) -> float:
    """Add up every size; an empty list gives 0."""
    total = 0.0
    for size in sizes:
        total += size
    return total


def largest(sizes: list[float]) -> float | None:
    """The biggest size, or None when the list is empty."""
    if not sizes:
        return None
    biggest = sizes[0]
    for size in sizes[1:]:
        if size > biggest:
            biggest = size
    return biggest


def count_at_least(sizes: list[float], threshold: float) -> int:
    """How many sizes are at least `threshold`."""
    count = 0
    for size in sizes:
        if size >= threshold:
            count += 1
    return count


def first_over(sizes: list[float], limit: float) -> float | None:
    """The first size bigger than `limit`, or None when there is none."""
    for size in sizes:
        if size > limit:
            return size
    return None
