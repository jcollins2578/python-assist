"""Checks for exercise gis-01. Each docstring says, in plain words, what is expected.

Every shape here is in feet.
"""

from parcel_shapes import acres, buildable, neighbours, repaired
from shapely.geometry import Polygon, box

ONE_ACRE = box(0, 0, 200, 217.8)


def test_acres():
    """A 200 by 217.8 foot parcel is 1.0 acre; a 100-foot square is 0.23 acres."""
    assert acres(ONE_ACRE) == 1.0
    assert acres(box(0, 0, 100, 100)) == 0.23


def test_buildable_area():
    """A 10-foot setback leaves 180 by 197.8 feet: 35,604 square feet, corners square."""
    inner = buildable(ONE_ACRE, 10)
    assert abs(inner.area - 35_604) < 0.01
    assert inner.equals(box(10, 10, 190, 207.8))


def test_a_setback_too_big_leaves_nothing():
    """A 150-foot setback on the one-acre parcel leaves an empty shape."""
    assert buildable(ONE_ACRE, 150).is_empty


def test_neighbours_share_an_edge():
    """In a 2 by 2 grid, A's neighbours are B and C; D touches A only at a corner."""
    grid = {
        "A": box(0, 0, 100, 100),
        "B": box(100, 0, 200, 100),
        "C": box(0, 100, 100, 200),
        "D": box(100, 100, 200, 200),
    }
    assert neighbours("A", grid) == ["B", "C"]
    assert neighbours("D", grid) == ["B", "C"]


def test_a_lone_parcel_has_no_neighbours():
    """A parcel far from the others has no neighbours."""
    parcels = {"A": box(0, 0, 100, 100), "Z": box(500, 500, 600, 600)}
    assert neighbours("A", parcels) == []


def test_repaired():
    """A bowtie becomes valid, with its true area of 50; a valid parcel comes back as it is."""
    bowtie = Polygon([(0, 0), (10, 10), (10, 0), (0, 10)])
    fixed = repaired(bowtie)
    assert fixed.is_valid
    assert fixed.area == 50
    assert repaired(ONE_ACRE).equals(ONE_ACRE)
