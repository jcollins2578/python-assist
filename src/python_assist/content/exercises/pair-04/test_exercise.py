"""Checks for exercise pair-04. Each docstring says, in plain words, what is expected."""

from parcel_stats import average, largest, note


def test_largest():
    """largest([1.5, 12, 0.4, 3.75], 2) gives [12, 3.75]: two values, largest first."""
    assert largest([1.5, 12, 0.4, 3.75], 2) == [12, 3.75]


def test_largest_of_more_than_there_are():
    """Asking for more values than there are gives them all, largest first."""
    assert largest([1, 3, 2], 5) == [3, 2, 1]


def test_average_keeps_the_decimals():
    """average([1.5, 2.25, 0.4]) is about 1.383, not a whole number."""
    assert abs(average([1.5, 2.25, 0.4]) - 1.3833) < 0.001


def test_average_of_nothing():
    """average([]) gives 0.0."""
    assert average([]) == 0.0


def test_note_adds_to_a_list_you_give():
    """note("P-1", "flood zone", notes) adds "P-1: flood zone" to that list."""
    notes = ["P-0: corner lot"]
    assert note("P-1", "flood zone", notes) == ["P-0: corner lot", "P-1: flood zone"]


def test_each_call_without_a_list_starts_fresh():
    """Two calls without a list each give a list with only their own note."""
    first = note("P-1", "flood zone")
    second = note("P-2", "easement")
    assert first == ["P-1: flood zone"]
    assert second == ["P-2: easement"]
