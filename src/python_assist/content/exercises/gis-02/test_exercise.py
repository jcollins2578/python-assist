"""Checks for exercise gis-02. Each docstring says, in plain words, what is expected."""

from coordinates import distance_km, reproject, to_web_mercator, utm_epsg
from shapely.geometry import Point, box

TRENTON = (-74.7429, 40.2206)
PHILADELPHIA = (-75.1652, 39.9526)


def test_web_mercator():
    """(-74, 40) is about (-8,237,642.32, 4,865,942.28) in Web Mercator; (0, 0) stays (0, 0)."""
    x, y = to_web_mercator(-74.0, 40.0)
    assert abs(x - -8_237_642.3187) < 0.01
    assert abs(y - 4_865_942.2795) < 0.01
    assert all(abs(value) < 1e-6 for value in to_web_mercator(0.0, 0.0))


def test_utm_zones():
    """Trenton is in EPSG:32618 (zone 18 north); Sydney in EPSG:32756 (zone 56 south)."""
    assert utm_epsg(*TRENTON) == "EPSG:32618"
    assert utm_epsg(151.21, -33.87) == "EPSG:32756"


def test_utm_zones_at_the_edges():
    """Longitude -180 is zone 1; 179.9 is zone 60."""
    assert utm_epsg(-180.0, 10.0) == "EPSG:32601"
    assert utm_epsg(179.9, 10.0) == "EPSG:32660"


def test_distance_along_the_earth():
    """Trenton City Hall to Philadelphia City Hall is about 46.719 km."""
    assert abs(distance_km(TRENTON, PHILADELPHIA) - 46.719) < 0.001


def test_reproject_a_square():
    """A 0.01° square at the equator covers about 1,239,203 m² in Web Mercator."""
    square = reproject(box(0, 0, 0.01, 0.01), "EPSG:4326", "EPSG:3857")
    assert abs(square.area - 1_239_202.909) < 1


def test_reproject_there_and_back():
    """Converting Trenton to Web Mercator and back gives the same point."""
    there = reproject(Point(TRENTON), "EPSG:4326", "EPSG:3857")
    back = reproject(there, "EPSG:3857", "EPSG:4326")
    assert back.distance(Point(TRENTON)) < 1e-9
