"""Checks for exercise py-05. Each docstring says, in plain words, what is expected."""

from transform import acres_by_id, large_parcel_ids, squares_of_evens, zone_set

RECORDS = [
    {"id": "P-0012", "acres": 3.75, "zoning": "R-2"},
    {"id": "P-0013", "acres": 0.40, "zoning": "C-1"},
    {"id": "P-0014", "acres": 12.5, "zoning": "I-1"},
    {"id": "P-0015", "acres": 1.20, "zoning": "R-2"},
]


def test_squares_of_evens():
    """squares_of_evens of 1 to 10 gives [4, 16, 36, 64, 100]."""
    assert squares_of_evens(list(range(1, 11))) == [4, 16, 36, 64, 100]


def test_squares_of_nothing():
    """squares_of_evens([]) gives []."""
    assert squares_of_evens([]) == []


def test_large_parcel_ids_keeps_the_order():
    """large_parcel_ids(records, 2.5) gives ["P-0012", "P-0014"], in that order."""
    assert large_parcel_ids(RECORDS, 2.5) == ["P-0012", "P-0014"]


def test_acres_by_id():
    """acres_by_id(records)["P-0013"] is 0.40, and there is one entry per record."""
    found = acres_by_id(RECORDS)
    assert found["P-0013"] == 0.40
    assert len(found) == 4


def test_zone_set():
    """zone_set(records) gives the set {"R-2", "C-1", "I-1"}."""
    assert zone_set(RECORDS) == {"R-2", "C-1", "I-1"}
