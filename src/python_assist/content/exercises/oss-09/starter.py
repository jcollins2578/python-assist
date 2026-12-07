"""Exercise oss-09: a parcel database.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import sqlite3
from pathlib import Path


def connect(path: Path) -> sqlite3.Connection:
    """Open the database, making the parcel table if it is not there yet."""
    raise NotImplementedError("Write connect")


def add_parcels(connection: sqlite3.Connection, rows: list[tuple[str, float, str]]) -> None:
    """Save (parcel_id, acres, zoning) rows, all of them or none."""
    raise NotImplementedError("Write add_parcels")


def total_acres(connection: sqlite3.Connection, zoning: str | None = None) -> float:
    """The sum of the acres, of one zoning when one is given; 0.0 when there are none."""
    raise NotImplementedError("Write total_acres")


def count_by_zoning(connection: sqlite3.Connection) -> dict[str, int]:
    """The number of parcels for each zoning, in alphabetical order."""
    raise NotImplementedError("Write count_by_zoning")
