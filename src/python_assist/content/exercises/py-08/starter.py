"""Exercise py-08: parcel files.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import csv
import json
from pathlib import Path


def read_parcels(path: Path) -> list[dict]:
    """One dictionary per row of a parcels CSV file, with acres as a float."""
    raise NotImplementedError("Write read_parcels")


def write_summary(parcels: list[dict], path: Path) -> None:
    """Write the count, the total acres and the zonings as a JSON file."""
    raise NotImplementedError("Write write_summary")


def csv_files(folder: Path) -> list[str]:
    """The names of the .csv files directly inside a folder, sorted."""
    raise NotImplementedError("Write csv_files")
