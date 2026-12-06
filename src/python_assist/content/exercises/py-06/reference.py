"""Exercise py-06: your own functions. A reference solution."""


def price_per_square_foot(price: float, square_feet: float) -> float:
    """The price divided by the area, rounded to cents."""
    if square_feet <= 0:
        raise ValueError("square_feet must be more than zero")
    return round(price / square_feet, 2)


def assessed_value(acres: float, value_per_acre: float, *, minimum: float = 0.0) -> float:
    """Acres times value per acre, but never less than `minimum`."""
    return max(acres * value_per_acre, minimum)


def describe(parcel_id: str, acres: float, zoning: str = "unzoned") -> str:
    """Text such as "P-0012: 3.75 acres, R-2"."""
    return f"{parcel_id}: {acres:.2f} acres, {zoning}"
