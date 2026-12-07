"""Exercise oss-09: a parcel database. A reference solution."""

import sqlite3
from pathlib import Path


def connect(path: Path) -> sqlite3.Connection:
    """Open the database, making the parcel table if it is not there yet."""
    connection = sqlite3.connect(path)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS parcel ("
        "parcel_id TEXT PRIMARY KEY, acres REAL NOT NULL, zoning TEXT NOT NULL)"
    )
    return connection


def add_parcels(connection: sqlite3.Connection, rows: list[tuple[str, float, str]]) -> None:
    """Save (parcel_id, acres, zoning) rows, all of them or none."""
    with connection:
        connection.executemany("INSERT INTO parcel VALUES (?, ?, ?)", rows)


def total_acres(connection: sqlite3.Connection, zoning: str | None = None) -> float:
    """The sum of the acres, of one zoning when one is given; 0.0 when there are none."""
    if zoning is None:
        row = connection.execute("SELECT SUM(acres) FROM parcel").fetchone()
    else:
        row = connection.execute("SELECT SUM(acres) FROM parcel WHERE zoning = ?", (zoning,))
        row = row.fetchone()
    return row[0] or 0.0


def count_by_zoning(connection: sqlite3.Connection) -> dict[str, int]:
    """The number of parcels for each zoning, in alphabetical order."""
    rows = connection.execute(
        "SELECT zoning, COUNT(*) FROM parcel GROUP BY zoning ORDER BY zoning"
    ).fetchall()
    return dict(rows)
