"""Checks for exercise py-10. Each docstring says, in plain words, what is expected."""

import pytest
from land import Parcel, Portfolio


def sample() -> Portfolio:
    portfolio = Portfolio("North side")
    portfolio.add(Parcel("P-1", 1.5, "R-1"))
    portfolio.add(Parcel("P-2", 2.25, "R-2"))
    portfolio.add(Parcel("P-3", 0.25, "R-1"))
    return portfolio


def test_square_feet():
    """Parcel("P-1", 2.0).square_feet() gives 87,120."""
    assert Parcel("P-1", 2.0).square_feet() == 87_120


def test_zoning_has_a_default():
    """A parcel made without a zoning has the zoning "unzoned"."""
    assert Parcel("P-1", 1.0).zoning == "unzoned"
    assert Parcel("P-2", 1.0, "R-2").zoning == "R-2"


def test_negative_acres_are_refused():
    """Parcel("P-1", -1) raises ValueError."""
    with pytest.raises(ValueError):
        Parcel("P-1", -1)


def test_add_and_len():
    """A portfolio starts empty, and len() counts the parcels you add."""
    assert len(Portfolio("Empty")) == 0
    assert len(sample()) == 3


def test_total_acres():
    """total_acres() adds the parcels' acres: 1.5 + 2.25 + 0.25 is 4.0."""
    assert sample().total_acres() == 4.0


def test_by_zoning_groups_the_ids():
    """by_zoning() gives {"R-1": ["P-1", "P-3"], "R-2": ["P-2"]}."""
    assert sample().by_zoning() == {"R-1": ["P-1", "P-3"], "R-2": ["P-2"]}


def test_each_portfolio_has_its_own_parcels():
    """Adding to one portfolio leaves another one empty."""
    first = Portfolio("First")
    second = Portfolio("Second")
    first.add(Parcel("P-1", 1.0))
    assert len(second) == 0
