"""Checks for exercise oss-09. Each docstring says, in plain words, what is expected.

Each check gets its own database file in tmp_path, an empty folder from pytest.
"""

import sqlite3

import pytest
from parcel_db import add_parcels, connect, count_by_zoning, total_acres

ROWS = [("P-1", 1.5, "R-1"), ("P-2", 2.25, "R-2"), ("P-3", 0.25, "R-1")]


@pytest.fixture
def database(tmp_path):
    connection = connect(tmp_path / "parcels.db")
    yield connection
    connection.close()


def test_connect_makes_the_table(database):
    """connect makes a table named parcel with parcel_id, acres and zoning."""
    columns = [row[1] for row in database.execute("PRAGMA table_info(parcel)")]
    assert columns == ["parcel_id", "acres", "zoning"]


def test_totals(database):
    """After adding three parcels, the total is 4.0 acres, and R-1's is 1.75."""
    add_parcels(database, ROWS)
    assert total_acres(database) == 4.0
    assert total_acres(database, "R-1") == 1.75


def test_no_parcels_total_zero(database):
    """With no parcels, or a zoning nobody has, the total is 0.0, not None."""
    assert total_acres(database) == 0.0
    add_parcels(database, ROWS)
    assert total_acres(database, "AG") == 0.0


def test_count_by_zoning(database):
    """count_by_zoning gives {"R-1": 2, "R-2": 1}, in alphabetical order."""
    add_parcels(database, [ROWS[1], ROWS[0], ROWS[2]])
    counts = count_by_zoning(database)
    assert counts == {"R-1": 2, "R-2": 1}
    assert list(counts) == ["R-1", "R-2"]


def test_all_or_nothing(database):
    """Adding rows with a duplicate id raises IntegrityError and saves none of them."""
    with pytest.raises(sqlite3.IntegrityError):
        add_parcels(database, [("P-9", 1.0, "R-1"), ("P-9", 2.0, "R-2")])
    assert total_acres(database) == 0.0


def test_the_data_stays_in_the_file(tmp_path):
    """Parcels are still there after the database is closed and opened again."""
    first = connect(tmp_path / "kept.db")
    add_parcels(first, ROWS)
    first.close()
    again = connect(tmp_path / "kept.db")
    assert total_acres(again) == 4.0
    again.close()


def test_a_quote_in_a_value_is_just_text(database):
    """A zoning with a quote in it is stored and found like any other text."""
    add_parcels(database, [("P-7", 3.0, "R-1'; DROP TABLE parcel; --")])
    assert total_acres(database, "R-1'; DROP TABLE parcel; --") == 3.0
