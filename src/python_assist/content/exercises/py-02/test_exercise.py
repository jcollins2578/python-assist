"""Checks for exercise py-02. Each docstring says, in plain words, what is expected."""

from labels import clean_name, money, parcel_label


def test_clean_name_squeezes_spaces():
    """clean_name("  main   street ") gives "Main Street"."""
    assert clean_name("  main   street ") == "Main Street"


def test_clean_name_fixes_capitals():
    """clean_name("OAK AVENUE") gives "Oak Avenue"."""
    assert clean_name("OAK AVENUE") == "Oak Avenue"


def test_parcel_label_pads_to_four_digits():
    """parcel_label(12) gives "Parcel 0012", and parcel_label(1234) gives "Parcel 1234"."""
    assert parcel_label(12) == "Parcel 0012"
    assert parcel_label(1234) == "Parcel 1234"


def test_money_has_commas_and_cents():
    """money(245000.5) gives "$245,000.50"."""
    assert money(245000.5) == "$245,000.50"


def test_money_for_zero_and_millions():
    """money(0) gives "$0.00", and money(1234567) gives "$1,234,567.00"."""
    assert money(0) == "$0.00"
    assert money(1234567) == "$1,234,567.00"
