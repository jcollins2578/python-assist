"""Exercise gis-03: read a GeoPackage by hand. A reference solution."""

import sqlite3
from pathlib import Path

import shapely

ENVELOPE_BYTES = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}


def layers(path: Path) -> list[str]:
    """The names of the feature layers in a GeoPackage, sorted."""
    connection = sqlite3.connect(path)
    try:
        rows = connection.execute(
            "SELECT table_name FROM gpkg_contents WHERE data_type = 'features' ORDER BY table_name"
        ).fetchall()
    finally:
        connection.close()
    return [name for (name,) in rows]


def crs(path: Path, table: str) -> str:
    """A layer's CRS as text, such as "EPSG:4326"."""
    connection = sqlite3.connect(path)
    try:
        organization, code = connection.execute(
            "SELECT s.organization, s.organization_coordsys_id "
            "FROM gpkg_geometry_columns AS g JOIN gpkg_spatial_ref_sys AS s ON g.srs_id = s.srs_id "
            "WHERE g.table_name = ?",
            (table,),
        ).fetchone()
    finally:
        connection.close()
    return f"{organization}:{code}"


def geometry(blob: bytes):
    """One stored geometry as a shapely shape."""
    if blob[:2] != b"GP":
        raise ValueError("not a GeoPackage geometry: it should start with GP")
    size = ENVELOPE_BYTES[(blob[3] >> 1) & 0b111]
    return shapely.from_wkb(blob[8 + size :])


def read_layer(path: Path, table: str) -> list[tuple[dict, object]]:
    """(attributes, shape) for each row of a layer."""
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        (column,) = connection.execute(
            "SELECT column_name FROM gpkg_geometry_columns WHERE table_name = ?", (table,)
        ).fetchone()
        rows = connection.execute(f'SELECT * FROM "{table}"').fetchall()
    finally:
        connection.close()
    found = []
    for row in rows:
        attributes = {key: row[key] for key in row.keys() if key not in ("fid", column)}
        found.append((attributes, geometry(row[column])))
    return found
