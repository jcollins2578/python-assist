"""Exercise py-02: tidy parcel labels. A reference solution."""


def clean_name(text: str) -> str:
    """Strip the outer spaces, squeeze inner runs of spaces to one, and use title case."""
    return " ".join(text.split()).title()


def parcel_label(number: int) -> str:
    """Label a parcel number with four digits: 12 becomes "Parcel 0012"."""
    return f"Parcel {number:04d}"


def money(value: float) -> str:
    """Format dollars with a $ sign, thousands commas and cents: "$245,000.50"."""
    return f"${value:,.2f}"
