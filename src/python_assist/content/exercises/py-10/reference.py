"""Exercise py-10: parcels as objects. A reference solution."""

from dataclasses import dataclass

SQUARE_FEET_PER_ACRE = 43_560


@dataclass
class Parcel:
    """One parcel of land."""

    parcel_id: str
    acres: float
    zoning: str = "unzoned"

    def __post_init__(self) -> None:
        if self.acres < 0:
            raise ValueError(f"acres cannot be negative: {self.acres}")

    def square_feet(self) -> float:
        """The area in square feet."""
        return self.acres * SQUARE_FEET_PER_ACRE


class Portfolio:
    """A named group of parcels."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.parcels: list[Parcel] = []

    def add(self, parcel: Parcel) -> None:
        """Add one parcel."""
        self.parcels.append(parcel)

    def total_acres(self) -> float:
        """The sum of the parcels' acres."""
        return sum(parcel.acres for parcel in self.parcels)

    def by_zoning(self) -> dict[str, list[str]]:
        """Each zoning, with the ids of its parcels in the order they were added."""
        groups: dict[str, list[str]] = {}
        for parcel in self.parcels:
            groups.setdefault(parcel.zoning, []).append(parcel.parcel_id)
        return groups

    def __len__(self) -> int:
        return len(self.parcels)
