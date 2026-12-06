"""Checks for exercise py-01. Each docstring says, in plain words, what is expected."""

import pytest
from units import acres_to_square_feet, parse_number, square_feet_to_acres


def test_one_acre():
    """acres_to_square_feet(1) gives 43,560."""
    assert acres_to_square_feet(1) == 43_560


def test_part_of_an_acre():
    """acres_to_square_feet(2.5) gives 108,900."""
    assert acres_to_square_feet(2.5) == pytest.approx(108_900)


def test_back_to_acres():
    """square_feet_to_acres(87_120) gives 2."""
    assert square_feet_to_acres(87_120) == pytest.approx(2)


def test_there_and_back():
    """Converting 3.75 acres to square feet and back gives 3.75 again."""
    assert square_feet_to_acres(acres_to_square_feet(3.75)) == pytest.approx(3.75)


def test_parse_number_handles_commas_and_spaces():
    """parse_number reads "43,560" as 43560 and " 3.75 " as 3.75."""
    assert parse_number("43,560") == 43_560
    assert parse_number(" 3.75 ") == 3.75


def test_parse_number_returns_a_float():
    """parse_number("12") returns the number 12.0, not the text "12"."""
    assert isinstance(parse_number("12"), float)
