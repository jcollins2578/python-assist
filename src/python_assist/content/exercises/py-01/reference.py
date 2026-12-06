"""Exercise py-01: acres and square feet. A reference solution."""

SQUARE_FEET_PER_ACRE = 43_560


def acres_to_square_feet(acres: float) -> float:
    """Convert acres to square feet."""
    return acres * SQUARE_FEET_PER_ACRE


def square_feet_to_acres(square_feet: float) -> float:
    """Convert square feet to acres."""
    return square_feet / SQUARE_FEET_PER_ACRE


def parse_number(text: str) -> float:
    """Read a number from text such as "43,560" or " 3.75 " and return it as a float."""
    return float(text.strip().replace(",", ""))
