"""The module your tests check in exercise py-11. Leave this file as it is."""

SQUARE_FEET_PER_ACRE = 43_560


def acres_to_square_feet(acres: float) -> float:
    """The area in square feet. Negative acres are refused with ValueError."""
    if acres < 0:
        raise ValueError("acres cannot be negative")
    return acres * SQUARE_FEET_PER_ACRE


def price_per_acre(price: float, acres: float) -> float:
    """The price divided by the acres, rounded to cents. Zero or fewer acres are refused."""
    if acres <= 0:
        raise ValueError("acres must be more than zero")
    return round(price / acres, 2)
