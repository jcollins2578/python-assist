"""Checks for exercise py-12. Each docstring says, in plain words, what is expected.

The checks write their own small CSV file into tmp_path, an empty folder from pytest.
"""

import json

import pytest
from report import main, summarize

ROWS = [
    {"parcel_id": "P-2", "acres": "2.25", "zoning": "R-2"},
    {"parcel_id": "P-1", "acres": "1.5", "zoning": "R-1"},
    {"parcel_id": "P-3", "acres": "0.4", "zoning": "R-1"},
]
CSV = "parcel_id,acres,zoning\nP-2,2.25,R-2\nP-1,1.5,R-1\nP-3,0.4,R-1\n"


@pytest.fixture
def parcels_csv(tmp_path):
    path = tmp_path / "parcels.csv"
    path.write_text(CSV, encoding="utf-8")
    return str(path)


def test_summarize_totals_each_zoning():
    """summarize gives {"R-1": 1.9, "R-2": 2.25}, with the zonings in sorted order."""
    summary = summarize(ROWS)
    assert summary == {"R-1": 1.9, "R-2": 2.25}
    assert list(summary) == ["R-1", "R-2"]


def test_main_prints_a_line_per_zoning_and_a_total(parcels_csv, capsys):
    """main(["parcels.csv"]) prints R-1, R-2 and the total, and returns 0."""
    assert main([parcels_csv]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == ["R-1: 1.90 acres", "R-2: 2.25 acres", "Total: 4.15 acres"]


def test_main_keeps_one_zoning(parcels_csv, capsys):
    """main([..., "--zoning", "R-2"]) prints only R-2 and its total."""
    assert main([parcels_csv, "--zoning", "R-2"]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == ["R-2: 2.25 acres", "Total: 2.25 acres"]


def test_main_prints_json(parcels_csv, capsys):
    """main([..., "--json"]) prints the summary as JSON."""
    assert main([parcels_csv, "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == {"R-1": 1.9, "R-2": 2.25}


def test_main_names_a_missing_file(tmp_path, capsys):
    """main(["missing.csv"]) returns 1 and names the file on standard error."""
    assert main([str(tmp_path / "missing.csv")]) == 1
    assert "missing.csv" in capsys.readouterr().err


def test_help_lists_the_options(capsys):
    """main(["--help"]) shows help that lists --zoning and --json."""
    with pytest.raises(SystemExit):
        main(["--help"])
    printed = capsys.readouterr().out
    assert "--zoning" in printed
    assert "--json" in printed
