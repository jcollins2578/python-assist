"""Checks for exercise oss-06. Each docstring says, in plain words, what is expected."""

import pytest
from versions import bump, newest, parse


def test_parse_gives_three_numbers():
    """parse("1.4.2") gives (1, 4, 2), and parse("v0.10.0") gives (0, 10, 0)."""
    assert parse("1.4.2") == (1, 4, 2)
    assert parse("v0.10.0") == (0, 10, 0)


def test_parse_refuses_other_shapes():
    """parse refuses "1.4", "1.4.x", "1.4.2.1" and "" with ValueError."""
    for text in ("1.4", "1.4.x", "1.4.2.1", ""):
        with pytest.raises(ValueError):
            parse(text)


def test_bump_patch():
    """Bumping the patch of "1.4.2" gives "1.4.3"."""
    assert bump("1.4.2", "patch") == "1.4.3"


def test_bump_resets_the_numbers_after_it():
    """Bumping the minor of "1.4.2" gives "1.5.0"; the major gives "2.0.0"."""
    assert bump("1.4.2", "minor") == "1.5.0"
    assert bump("1.4.2", "major") == "2.0.0"


def test_bump_refuses_an_unknown_part():
    """bump("1.4.2", "micro") raises ValueError."""
    with pytest.raises(ValueError):
        bump("1.4.2", "micro")


def test_newest_compares_numbers_not_text():
    """newest(["1.9.3", "1.10.0", "0.20.1"]) gives "1.10.0", not "1.9.3"."""
    assert newest(["1.9.3", "1.10.0", "0.20.1"]) == "1.10.0"
