"""Exercise py-08: parcel files. A reference solution."""

import csv
import json
from pathlib import Path


def read_parcels(path: Path) -> list[dict]:
    """One dictionary per row of a parcels CSV file, with acres as a float."""
    parcels = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            row["acres"] = float(row["acres"])
            parcels.append(row)
    return parcels


def write_summary(parcels: list[dict], path: Path) -> None:
    """Write the count, the total acres and the zonings as a JSON file."""
    summary = {
        "count": len(parcels),
        "total_acres": round(sum(parcel["acres"] for parcel in parcels), 2),
        "zonings": sorted({parcel["zoning"] for parcel in parcels}),
    }
    path.write_text(json.dumps(summary, indent=2), encoding="utf-8")


def csv_files(folder: Path) -> list[str]:
    """The names of the .csv files directly inside a folder, sorted."""
    return sorted(path.name for path in folder.glob("*.csv"))
