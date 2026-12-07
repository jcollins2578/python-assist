"""Exercise gis-01: parcel geometry. A reference solution."""

import shapely
from shapely.geometry import Polygon

SQUARE_FEET_PER_ACRE = 43_560


def acres(parcel: Polygon) -> float:
    """The parcel's area in acres, rounded to 3 decimals; the coordinates are in feet."""
    return round(parcel.area / SQUARE_FEET_PER_ACRE, 3)


def buildable(parcel: Polygon, setback: float) -> Polygon:
    """The part of the parcel at least `setback` feet from every edge, corners square."""
    return parcel.buffer(-setback, join_style="mitre")


def neighbours(parcel_id: str, parcels: dict[str, Polygon]) -> list[str]:
    """The ids of the parcels sharing an edge with this one, sorted."""
    target = parcels[parcel_id]
    return sorted(
        other_id
        for other_id, other in parcels.items()
        if other_id != parcel_id and target.intersection(other).length > 0
    )


def repaired(parcel: Polygon):
    """The parcel if it is valid; otherwise a valid version of it."""
    return parcel if parcel.is_valid else shapely.make_valid(parcel)
