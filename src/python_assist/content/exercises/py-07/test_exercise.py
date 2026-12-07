"""Checks for exercise py-07. Each docstring says, in plain words, what is expected."""

import pytest
from readings import parse_acres, total_acres, try_parse


def test_parse_a_plain_number():
    """parse_acres("3.75") gives 3.75."""
    assert parse_acres("3.75") == 3.75


def test_parse_ignores_spaces_and_units():
    """parse_acres(" 3.75 acres ") gives 3.75, and parse_acres("2 ac") gives 2.0."""
    assert parse_acres(" 3.75 acres ") == 3.75
    assert parse_acres("2 ac") == 2.0
    assert parse_acres("5 ACRES") == 5.0


def test_parse_ignores_thousands_commas():
    """parse_acres("1,250.5") gives 1250.5."""
    assert parse_acres("1,250.5") == 1250.5


def test_parse_refuses_text_that_is_not_a_number():
    """parse_acres("n/a") raises ValueError, and its message shows the text "n/a"."""
    with pytest.raises(ValueError, match="n/a"):
        parse_acres("n/a")
    with pytest.raises(ValueError):
        parse_acres("")


def test_try_parse_gives_none_instead_of_an_error():
    """try_parse("n/a") gives None, and try_parse("4") gives 4.0."""
    assert try_parse("n/a") is None
    assert try_parse("4") == 4.0


def test_total_keeps_the_unreadable_texts():
    """total_acres(["1.5", "x", "2 acres", ""]) gives (3.5, ["x", ""])."""
    assert total_acres(["1.5", "x", "2 acres", ""]) == (3.5, ["x", ""])
