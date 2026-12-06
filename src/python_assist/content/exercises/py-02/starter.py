"""Exercise py-02: tidy parcel labels.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""


def clean_name(text: str) -> str:
    """Strip the outer spaces, squeeze inner runs of spaces to one, and use title case."""
    raise NotImplementedError("Write clean_name")


def parcel_label(number: int) -> str:
    """Label a parcel number with four digits: 12 becomes "Parcel 0012"."""
    raise NotImplementedError("Write parcel_label")


def money(value: float) -> str:
    """Format dollars with a $ sign, thousands commas and cents: "$245,000.50"."""
    raise NotImplementedError("Write money")
