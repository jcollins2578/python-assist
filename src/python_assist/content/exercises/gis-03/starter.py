"""Exercise gis-03: read a GeoPackage by hand.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import sqlite3
from pathlib import Path

import shapely


def layers(path: Path) -> list[str]:
    """The names of the feature layers in a GeoPackage, sorted."""
    raise NotImplementedError("Write layers")


def crs(path: Path, table: str) -> str:
    """A layer's CRS as text, such as "EPSG:4326"."""
    raise NotImplementedError("Write crs")


def geometry(blob: bytes):
    """One stored geometry as a shapely shape."""
    raise NotImplementedError("Write geometry")


def read_layer(path: Path, table: str) -> list[tuple[dict, object]]:
    """(attributes, shape) for each row of a layer."""
    raise NotImplementedError("Write read_layer")
