"""Exercise py-11: tests that catch bugs. A reference solution."""

import pytest
from area import acres_to_square_feet, price_per_acre


def test_one_acre_is_43560_square_feet():
    """One acre is 43,560 square feet."""
    assert acres_to_square_feet(1) == 43_560


def test_negative_acres_are_refused():
    """Negative acres raise ValueError."""
    with pytest.raises(ValueError):
        acres_to_square_feet(-1)


def test_price_per_acre_divides_the_price_by_the_acres():
    """100,000 for 2 acres is 50,000 an acre."""
    assert price_per_acre(100_000, 2) == 50_000


def test_price_per_acre_rounds_to_cents():
    """100,000 for 3 acres is 33,333.33 an acre."""
    assert price_per_acre(100_000, 3) == 33_333.33


def test_zero_acres_are_refused():
    """Zero acres raise ValueError rather than dividing by zero."""
    with pytest.raises(ValueError):
        price_per_acre(100_000, 0)
