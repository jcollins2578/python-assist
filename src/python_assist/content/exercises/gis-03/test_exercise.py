"""Checks for exercise gis-03. Each docstring says, in plain words, what is expected.

The checks build their own small GeoPackage in tmp_path: two feature layers, one table
that is not a layer, and geometries stored with and without an envelope.
"""

import sqlite3
import struct

import pytest
import shapely
from gpkg_reader import crs, geometry, layers, read_layer
from shapely.geometry import Point, box


def blob(shape, srs_id: int, with_envelope: bool) -> bytes:
    """A geometry as a GeoPackage stores it: GP, version, flags, CRS id, envelope, WKB."""
    flags = 0b0000_0001 | ((1 if with_envelope else 0) << 1)
    header = b"GP" + bytes([0, flags]) + struct.pack("<i", srs_id)
    if with_envelope:
        minx, miny, maxx, maxy = shape.bounds
        header += struct.pack("<4d", minx, maxx, miny, maxy)
    return header + shapely.to_wkb(shape)


@pytest.fixture
def gpkg(tmp_path):
    path = tmp_path / "county.gpkg"
    connection = sqlite3.connect(path)
    connection.executescript("""
        CREATE TABLE gpkg_spatial_ref_sys (srs_name TEXT, srs_id INTEGER PRIMARY KEY,
            organization TEXT, organization_coordsys_id INTEGER, definition TEXT);
        CREATE TABLE gpkg_contents (table_name TEXT PRIMARY KEY, data_type TEXT, srs_id INTEGER);
        CREATE TABLE gpkg_geometry_columns (table_name TEXT, column_name TEXT,
            geometry_type_name TEXT, srs_id INTEGER, z INTEGER, m INTEGER);
        CREATE TABLE parcels (fid INTEGER PRIMARY KEY, geom BLOB, parcel_id TEXT, acres REAL);
        CREATE TABLE wells (fid INTEGER PRIMARY KEY, location BLOB, depth_ft REAL);
        CREATE TABLE owners (fid INTEGER PRIMARY KEY, name TEXT);
        INSERT INTO gpkg_spatial_ref_sys VALUES
            ('WGS 84', 4326, 'EPSG', 4326, 'GEOGCS[...]'),
            ('NAD83 / New Jersey (ftUS)', 3424, 'EPSG', 3424, 'PROJCS[...]');
        INSERT INTO gpkg_contents VALUES
            ('wells', 'features', 3424), ('parcels', 'features', 4326), ('owners', 'attributes', 0);
        INSERT INTO gpkg_geometry_columns VALUES
            ('parcels', 'geom', 'POLYGON', 4326, 0, 0), ('wells', 'location', 'POINT', 3424, 0, 0);
    """)
    connection.executemany(
        "INSERT INTO parcels (geom, parcel_id, acres) VALUES (?, ?, ?)",
        [
            (blob(box(-74.743, 40.2205, -74.742, 40.2212), 4326, True), "P-0012", 3.75),
            (blob(box(-74.742, 40.2205, -74.7408, 40.2214), 4326, True), "P-0013", 0.4),
        ],
    )
    connection.execute(
        "INSERT INTO wells (location, depth_ft) VALUES (?, ?)",
        (blob(Point(424_300, 505_363), 3424, False), 120.0),
    )
    connection.commit()
    connection.close()
    return path


def test_layers_are_the_feature_tables(gpkg):
    """layers gives ["parcels", "wells"]: sorted, and without the owners table."""
    assert layers(gpkg) == ["parcels", "wells"]


def test_crs_of_each_layer(gpkg):
    """parcels is in EPSG:4326, and wells in EPSG:3424."""
    assert crs(gpkg, "parcels") == "EPSG:4326"
    assert crs(gpkg, "wells") == "EPSG:3424"


def test_geometry_with_an_envelope():
    """A polygon stored with a 32-byte envelope reads back as the same polygon."""
    square = box(0, 0, 10, 10)
    assert geometry(blob(square, 4326, with_envelope=True)).equals(square)


def test_geometry_without_an_envelope():
    """A point stored with no envelope reads back as the same point."""
    point = Point(424_300, 505_363)
    assert geometry(blob(point, 3424, with_envelope=False)).equals(point)


def test_geometry_refuses_other_bytes():
    """Bytes that do not start with GP raise ValueError."""
    with pytest.raises(ValueError):
        geometry(shapely.to_wkb(Point(1, 2)))


def test_read_a_layer(gpkg):
    """read_layer gives each parcel's attributes, without fid and geom, and its shape."""
    rows = read_layer(gpkg, "parcels")
    assert [attributes for attributes, _ in rows] == [
        {"parcel_id": "P-0012", "acres": 3.75},
        {"parcel_id": "P-0013", "acres": 0.4},
    ]
    assert rows[0][1].equals(box(-74.743, 40.2205, -74.742, 40.2212))


def test_read_a_layer_with_another_geometry_column(gpkg):
    """The wells layer keeps its shapes in a column named location, not geom."""
    ((attributes, shape),) = read_layer(gpkg, "wells")
    assert attributes == {"depth_ft": 120.0}
    assert shape.equals(Point(424_300, 505_363))
