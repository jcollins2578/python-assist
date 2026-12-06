"""Checks for exercise py-03. Each docstring says, in plain words, what is expected."""

import pytest
from parcels import count_at_least, first_over, largest, total_acres


def test_total_acres_adds_up():
    """total_acres([0.4, 1.2, 2.5]) gives 4.1."""
    assert total_acres([0.4, 1.2, 2.5]) == pytest.approx(4.1)


def test_total_of_nothing_is_zero():
    """total_acres([]) gives 0."""
    assert total_acres([]) == 0


def test_largest_finds_the_biggest():
    """largest([0.4, 12.5, 6.0]) gives 12.5."""
    assert largest([0.4, 12.5, 6.0]) == 12.5


def test_largest_of_nothing_is_none():
    """largest([]) gives None."""
    assert largest([]) is None


def test_largest_leaves_the_list_alone():
    """largest() does not reorder or change the list it is given."""
    sizes = [3.0, 1.0, 2.0]
    largest(sizes)
    assert sizes == [3.0, 1.0, 2.0]


def test_count_includes_the_threshold():
    """count_at_least([0.4, 1.2, 2.5, 3.75, 6.0], 2.5) gives 3: a size equal to it counts."""
    assert count_at_least([0.4, 1.2, 2.5, 3.75, 6.0], 2.5) == 3


def test_first_over_keeps_the_order():
    """first_over([0.4, 6.0, 12.5], 5) gives 6.0, the first one over 5."""
    assert first_over([0.4, 6.0, 12.5], 5) == 6.0


def test_first_over_can_find_nothing():
    """first_over([0.4, 1.2], 5) gives None."""
    assert first_over([0.4, 1.2], 5) is None
