"""Exercise gis-01: parcel geometry.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import shapely
from shapely.geometry import Polygon

SQUARE_FEET_PER_ACRE = 43_560


def acres(parcel: Polygon) -> float:
    """The parcel's area in acres, rounded to 3 decimals; the coordinates are in feet."""
    raise NotImplementedError("Write acres")


def buildable(parcel: Polygon, setback: float) -> Polygon:
    """The part of the parcel at least `setback` feet from every edge, corners square."""
    raise NotImplementedError("Write buildable")


def neighbours(parcel_id: str, parcels: dict[str, Polygon]) -> list[str]:
    """The ids of the parcels sharing an edge with this one, sorted."""
    raise NotImplementedError("Write neighbours")


def repaired(parcel: Polygon):
    """The parcel if it is valid; otherwise a valid version of it."""
    raise NotImplementedError("Write repaired")
