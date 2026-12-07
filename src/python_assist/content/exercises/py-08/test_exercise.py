"""Checks for exercise py-08. Each docstring says, in plain words, what is expected.

Each check gets its own empty folder, tmp_path, from pytest, and writes its files there.
"""

import json

import pytest
from parcel_files import csv_files, read_parcels, write_summary

ROWS = "parcel_id,acres,zoning\nP-1,1.5,R-1\nP-2,2.25,R-2\nP-3,0.4,R-1\n"


@pytest.fixture
def parcels_csv(tmp_path):
    path = tmp_path / "parcels.csv"
    path.write_text(ROWS, encoding="utf-8")
    return path


def test_read_parcels_gives_one_dictionary_per_row(parcels_csv):
    """read_parcels reads the three rows of parcels.csv, with acres as numbers."""
    parcels = read_parcels(parcels_csv)
    assert len(parcels) == 3
    assert parcels[0]["parcel_id"] == "P-1"
    assert [parcel["acres"] for parcel in parcels] == [1.5, 2.25, 0.4]


def test_read_parcels_keeps_the_zoning_text(parcels_csv):
    """read_parcels keeps each zoning as text, such as "R-2"."""
    assert read_parcels(parcels_csv)[1]["zoning"] == "R-2"


def test_read_parcels_of_a_missing_file(tmp_path):
    """read_parcels raises FileNotFoundError for a file that does not exist."""
    with pytest.raises(FileNotFoundError):
        read_parcels(tmp_path / "missing.csv")


def test_write_summary_writes_json(parcels_csv, tmp_path):
    """write_summary writes count 3, total_acres 4.15 and zonings ["R-1", "R-2"]."""
    target = tmp_path / "summary.json"
    write_summary(read_parcels(parcels_csv), target)
    summary = json.loads(target.read_text(encoding="utf-8"))
    assert summary == {"count": 3, "total_acres": 4.15, "zonings": ["R-1", "R-2"]}


def test_csv_files_lists_only_csv_files(tmp_path):
    """csv_files lists only the .csv files in the folder, sorted by name."""
    for name in ("b.csv", "a.csv", "notes.txt", "c.json"):
        (tmp_path / name).write_text("", encoding="utf-8")
    assert csv_files(tmp_path) == ["a.csv", "b.csv"]


def test_csv_files_of_an_empty_folder(tmp_path):
    """csv_files of an empty folder gives an empty list."""
    assert csv_files(tmp_path) == []
