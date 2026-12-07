import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # GeoPackages

    A **GeoPackage** (`.gpkg`) is a SQLite database with a few standard tables: one file can
    hold many layers, their coordinate systems and their indexes. It is QGIS's default
    format. Because it is SQLite, Python's own `sqlite3` can open it; shapely reads the
    geometries. This notebook builds a small GeoPackage, then takes it apart.
    """)
    return


@app.cell
def _(mo):
    try:
        import shapely
        from shapely.geometry import box
    except ImportError:
        shapely = None
    mo.stop(
        shapely is None,
        mo.callout(
            mo.md(
                "This notebook needs the GIS extra. In Python Assist's folder, run "
                '`uv tool install --editable ".[gis]" --force`, then open it again.'
            ),
            kind="warn",
        ),
    )
    return box, shapely


@app.cell
def _(shapely):
    import sqlite3
    import struct
    import tempfile
    from pathlib import Path

    WGS84 = (
        'GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563]],'
        'PRIMEM["Greenwich",0],UNIT["degree",0.0174532925199433],AUTHORITY["EPSG","4326"]]'
    )

    def geometry_blob(geometry, srs_id: int) -> bytes:
        """A geometry as GeoPackage stores it: a short header, its envelope, then WKB."""
        minx, miny, maxx, maxy = geometry.bounds
        flags = 0b0000_0011  # little-endian numbers, and an envelope of 4 numbers
        header = b"GP" + bytes([0, flags]) + struct.pack("<i", srs_id)
        return header + struct.pack("<4d", minx, maxx, miny, maxy) + shapely.to_wkb(geometry)

    def make_geopackage(path: Path, table: str, rows: list[tuple[str, str, object]]) -> None:
        """Write a minimal GeoPackage with one polygon layer in WGS 84."""
        with sqlite3.connect(path) as connection:
            connection.execute("PRAGMA application_id = 1196444487")  # "GPKG"
            connection.execute("PRAGMA user_version = 10400")  # version 1.4
            connection.executescript(f"""
                CREATE TABLE gpkg_spatial_ref_sys (srs_name TEXT NOT NULL,
                    srs_id INTEGER PRIMARY KEY, organization TEXT NOT NULL,
                    organization_coordsys_id INTEGER NOT NULL, definition TEXT NOT NULL,
                    description TEXT);
                CREATE TABLE gpkg_contents (table_name TEXT PRIMARY KEY, data_type TEXT NOT NULL,
                    identifier TEXT UNIQUE, description TEXT DEFAULT '',
                    last_change DATETIME NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
                    min_x DOUBLE, min_y DOUBLE, max_x DOUBLE, max_y DOUBLE, srs_id INTEGER);
                CREATE TABLE gpkg_geometry_columns (table_name TEXT NOT NULL,
                    column_name TEXT NOT NULL, geometry_type_name TEXT NOT NULL,
                    srs_id INTEGER NOT NULL, z TINYINT NOT NULL, m TINYINT NOT NULL,
                    PRIMARY KEY (table_name, column_name));
                CREATE TABLE {table} (fid INTEGER PRIMARY KEY AUTOINCREMENT, geom POLYGON,
                    parcel_id TEXT, zoning TEXT);
            """)
            connection.executemany(
                "INSERT INTO gpkg_spatial_ref_sys VALUES (?, ?, ?, ?, ?, ?)",
                [
                    ("Undefined cartesian", -1, "NONE", -1, "undefined", None),
                    ("Undefined geographic", 0, "NONE", 0, "undefined", None),
                    ("WGS 84", 4326, "EPSG", 4326, WGS84, "longitude and latitude"),
                ],
            )
            minx, miny, maxx, maxy = shapely.GeometryCollection([g for *_, g in rows]).bounds
            connection.execute(
                "INSERT INTO gpkg_contents (table_name, data_type, identifier, min_x, min_y, "
                "max_x, max_y, srs_id) VALUES (?, 'features', ?, ?, ?, ?, ?, 4326)",
                (table, table, minx, miny, maxx, maxy),
            )
            connection.execute(
                "INSERT INTO gpkg_geometry_columns VALUES (?, 'geom', 'POLYGON', 4326, 0, 0)",
                (table,),
            )
            connection.executemany(
                f"INSERT INTO {table} (geom, parcel_id, zoning) VALUES (?, ?, ?)",
                [(geometry_blob(g, 4326), parcel_id, zoning) for parcel_id, zoning, g in rows],
            )

    return Path, WGS84, geometry_blob, make_geopackage, sqlite3, struct, tempfile


@app.cell
def _(Path, box, make_geopackage, tempfile):
    gpkg = Path(tempfile.mkdtemp(prefix="pyassist-gpkg-")) / "parcels.gpkg"
    make_geopackage(
        gpkg,
        "parcels",
        [
            ("P-0012", "R-2", box(-74.7430, 40.2205, -74.7420, 40.2212)),
            ("P-0013", "R-1", box(-74.7420, 40.2205, -74.7408, 40.2214)),
            ("P-0014", "AG", box(-74.7408, 40.2200, -74.7380, 40.2220)),
            ("P-0016", "R-2", box(-74.7430, 40.2212, -74.7420, 40.2220)),
        ],
    )
    return (gpkg,)


@app.cell
def _(gpkg, mo, sqlite3):
    with sqlite3.connect(gpkg) as _connection:
        _tables = [
            row[0]
            for row in _connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
            )
        ]
        _contents = _connection.execute(
            "SELECT table_name, data_type, srs_id FROM gpkg_contents"
        ).fetchall()
        _columns = _connection.execute(
            "SELECT table_name, column_name, geometry_type_name, srs_id FROM gpkg_geometry_columns"
        ).fetchall()
    mo.md(
        f"Saved to `{gpkg}`; open it in QGIS by dragging it onto the map.\n\n"
        f"Its tables: `{_tables}`.\n\n"
        f"`gpkg_contents` lists the layers: `{_contents}`.\n\n"
        f"`gpkg_geometry_columns` says where each layer keeps its shapes: `{_columns}`."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Inside a geometry

    Each shape is stored as bytes: `GP`, a version, flags that say how the numbers are
    stored and whether an envelope (the bounding box) follows, the CRS's id, the envelope,
    and then the shape in **WKB**, the standard binary form that shapely reads.
    """)
    return


@app.cell
def _(gpkg, mo, shapely, sqlite3, struct):
    def read_blob(blob: bytes):
        """Skip the GeoPackage header and envelope, and read the WKB that follows."""
        flags = blob[3]
        envelope = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(flags >> 1) & 0b111]
        return shapely.from_wkb(blob[8 + envelope :])

    with sqlite3.connect(gpkg) as _connection:
        _blob, _parcel = _connection.execute("SELECT geom, parcel_id FROM parcels").fetchone()
    _srs = struct.unpack("<i", _blob[4:8])[0]
    mo.md(
        f"The first 8 bytes of {_parcel}: `{_blob[:8].hex(' ')}`: the letters GP, version "
        f"{_blob[2]}, flags {_blob[3]:08b}, CRS {_srs}. Then a 32-byte envelope, then WKB.\n\n"
        f"Read back: `{read_blob(_blob).wkt}`"
    )
    return (read_blob,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    The attributes are ordinary columns, so plain SQL answers questions about them. Set
    `by_zoning` to the number of parcels for each zoning, using one `SELECT ... GROUP BY`
    on the `parcels` table.
    """)
    return


@app.cell
def _(gpkg, sqlite3):
    with sqlite3.connect(gpkg) as _connection:
        by_zoning = {}
    return (by_zoning,)


@app.cell
def _(by_zoning, mo):
    if by_zoning == {"AG": 1, "R-1": 1, "R-2": 2}:
        _message = mo.callout(mo.md(f"Right: `{by_zoning}`."), kind="success")
    else:
        _message = mo.callout(
            mo.md(
                "Not yet: inside the `with` block, `by_zoning = dict(_connection.execute("
                '"SELECT zoning, COUNT(*) FROM parcels GROUP BY zoning"))`.'
            ),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Let a library do the reading and writing for real work: QGIS, GDAL's `ogr2ogr`, or
      `pyogrio` and `geopandas` in Python. Knowing what is inside helps when one goes wrong.
    - A GeoPackage is a single file you can copy, email or keep in git (if it is small), and
      each layer keeps its own CRS.
    - Big layers need the spatial index tables (`rtree_<table>_<column>`), which QGIS and
      GDAL create; `pyassist explore spatial-index` shows why.
    """)
    return


if __name__ == "__main__":
    app.run()
