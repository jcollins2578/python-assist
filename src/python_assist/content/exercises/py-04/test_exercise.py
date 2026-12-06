"""Checks for exercise py-04. Each docstring says, in plain words, what is expected."""

from zoning import bounds, count_by_zone, index_by_id, missing_ids

RECORDS = [
    {"id": "P-0012", "acres": 3.75, "zoning": "R-2"},
    {"id": "P-0013", "acres": 0.40, "zoning": "C-1"},
    {"id": "P-0014", "acres": 12.5, "zoning": "I-1"},
    {"id": "P-0015", "acres": 1.20, "zoning": "R-2"},
]


def test_count_by_zone():
    """count_by_zone counts 2 R-2 records, 1 C-1 and 1 I-1."""
    assert count_by_zone(RECORDS) == {"R-2": 2, "C-1": 1, "I-1": 1}


def test_count_of_no_records():
    """count_by_zone([]) gives an empty dictionary."""
    assert count_by_zone([]) == {}


def test_index_by_id_finds_a_record():
    """index_by_id(records)["P-0014"] is the whole P-0014 record."""
    index = index_by_id(RECORDS)
    assert index["P-0014"]["acres"] == 12.5
    assert len(index) == 4


def test_missing_ids_is_a_set_difference():
    """missing_ids(["P-1", "P-2", "P-3"], ["P-2"]) gives the set {"P-1", "P-3"}."""
    assert missing_ids(["P-1", "P-2", "P-3"], ["P-2"]) == {"P-1", "P-3"}


def test_bounds_of_three_points():
    """bounds([(2, 5), (-1, 3), (4, 8)]) gives the tuple (-1, 3, 4, 8)."""
    result = bounds([(2, 5), (-1, 3), (4, 8)])
    assert result == (-1, 3, 4, 8)
    assert isinstance(result, tuple)
