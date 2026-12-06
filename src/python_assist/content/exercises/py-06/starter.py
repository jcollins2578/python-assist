"""Exercise py-06: your own functions.

Replace each `raise NotImplementedError(...)` line with your own code, change the
signatures the task asks for, save, then run:

    pyassist check
"""


def price_per_square_foot(price: float, square_feet: float) -> float:
    """The price divided by the area, rounded to cents."""
    raise NotImplementedError("Write price_per_square_foot")


def assessed_value(acres: float, value_per_acre: float, minimum: float = 0.0) -> float:
    """Acres times value per acre, but never less than `minimum`."""
    raise NotImplementedError("Write assessed_value")


def describe(parcel_id: str, acres: float, zoning: str) -> str:
    """Text such as "P-0012: 3.75 acres, R-2"."""
    raise NotImplementedError("Write describe")
