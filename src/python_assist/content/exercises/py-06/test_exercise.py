"""Checks for exercise py-06. Each docstring says, in plain words, what is expected."""

import pytest
from pricing import assessed_value, describe, price_per_square_foot


def test_price_per_square_foot_rounds_to_cents():
    """price_per_square_foot(325_000, 1_850) gives 175.68."""
    assert price_per_square_foot(325_000, 1_850) == 175.68


def test_price_per_square_foot_refuses_no_area():
    """price_per_square_foot raises ValueError when square_feet is 0 or less."""
    with pytest.raises(ValueError):
        price_per_square_foot(100_000, 0)
    with pytest.raises(ValueError):
        price_per_square_foot(100_000, -5)


def test_assessed_value_multiplies():
    """assessed_value(2, 50_000) gives 100,000."""
    assert assessed_value(2, 50_000) == 100_000


def test_assessed_value_has_a_floor():
    """assessed_value(0.1, 50_000, minimum=10_000) gives 10,000, the minimum."""
    assert assessed_value(0.1, 50_000, minimum=10_000) == 10_000


def test_minimum_must_be_named():
    """assessed_value(1, 2, 3) is refused: minimum must be passed by name."""
    with pytest.raises(TypeError):
        assessed_value(1, 2, 3)


def test_describe_a_parcel():
    """describe("P-0012", 3.75, "R-2") gives "P-0012: 3.75 acres, R-2"."""
    assert describe("P-0012", 3.75, "R-2") == "P-0012: 3.75 acres, R-2"


def test_describe_has_a_default_zoning():
    """describe("P-0013", 0.4) gives "P-0013: 0.40 acres, unzoned"."""
    assert describe("P-0013", 0.4) == "P-0013: 0.40 acres, unzoned"
