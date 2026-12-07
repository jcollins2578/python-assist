"""Exercise py-10: parcels as objects.

Add the missing field and checks, replace each `raise NotImplementedError(...)` line with your
own code, save, then run:

    pyassist check
"""

from dataclasses import dataclass

SQUARE_FEET_PER_ACRE = 43_560


@dataclass
class Parcel:
    """One parcel of land."""

    parcel_id: str
    acres: float
    # Add zoning here, with the default "unzoned", and refuse negative acres.

    def square_feet(self) -> float:
        """The area in square feet."""
        raise NotImplementedError("Write Parcel.square_feet")


class Portfolio:
    """A named group of parcels."""

    def __init__(self, name: str) -> None:
        self.name = name
        # Start with an empty list of parcels here.

    def add(self, parcel: Parcel) -> None:
        """Add one parcel."""
        raise NotImplementedError("Write Portfolio.add")

    def total_acres(self) -> float:
        """The sum of the parcels' acres."""
        raise NotImplementedError("Write Portfolio.total_acres")

    def by_zoning(self) -> dict[str, list[str]]:
        """Each zoning, with the ids of its parcels in the order they were added."""
        raise NotImplementedError("Write Portfolio.by_zoning")
