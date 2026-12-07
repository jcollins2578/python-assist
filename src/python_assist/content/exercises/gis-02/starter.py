"""Exercise gis-02: coordinates with pyproj.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import shapely
from pyproj import Geod, Transformer


def to_web_mercator(lon: float, lat: float) -> tuple[float, float]:
    """(x, y) in EPSG:3857 for a longitude and latitude in WGS 84."""
    raise NotImplementedError("Write to_web_mercator")


def utm_epsg(lon: float, lat: float) -> str:
    """The EPSG code of the WGS 84 UTM zone the point falls in, such as "EPSG:32618"."""
    raise NotImplementedError("Write utm_epsg")


def distance_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    """The distance between two (lon, lat) points along the Earth, in kilometres."""
    raise NotImplementedError("Write distance_km")


def reproject(geometry, source: str, target: str):
    """The geometry converted from the source CRS to the target CRS."""
    raise NotImplementedError("Write reproject")
