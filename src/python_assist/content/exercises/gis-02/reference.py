"""Exercise gis-02: coordinates with pyproj. A reference solution."""

import shapely
from pyproj import Geod, Transformer

TO_WEB_MERCATOR = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
WGS84 = Geod(ellps="WGS84")


def to_web_mercator(lon: float, lat: float) -> tuple[float, float]:
    """(x, y) in EPSG:3857 for a longitude and latitude in WGS 84."""
    return TO_WEB_MERCATOR.transform(lon, lat)


def utm_epsg(lon: float, lat: float) -> str:
    """The EPSG code of the WGS 84 UTM zone the point falls in, such as "EPSG:32618"."""
    zone = min(int((lon + 180) // 6) + 1, 60)
    return f"EPSG:{(32600 if lat >= 0 else 32700) + zone}"


def distance_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    """The distance between two (lon, lat) points along the Earth, in kilometres."""
    return WGS84.inv(*a, *b)[2] / 1000


def reproject(geometry, source: str, target: str):
    """The geometry converted from the source CRS to the target CRS."""
    transformer = Transformer.from_crs(source, target, always_xy=True)
    return shapely.transform(geometry, transformer.transform, interleaved=False)
