"""Exercise pair-06: refactor without changing what it does. A reference solution."""

RESIDENTIAL = frozenset({"R-1", "R-2"})
COMMERCIAL = "C-1"
RUSH_FACTOR = 1.5
MAXIMUM_FEE = 5000


def base_fee(acres: float, zoning: str) -> float:
    """The fee before rush and the cap, by zoning."""
    if zoning in RESIDENTIAL:
        return 150 + max(acres - 1, 0) * 75
    if zoning == COMMERCIAL:
        return 400 + acres * 120
    return 200 + max(acres - 10, 0) * 10


def permit_fee(acres: float, zoning: str, rush: bool = False) -> float:
    """The permit fee for a parcel: the same answer legacy_fees.calc gives."""
    fee = base_fee(acres, zoning)
    if rush:
        fee *= RUSH_FACTOR
    return round(min(fee, MAXIMUM_FEE), 2)
