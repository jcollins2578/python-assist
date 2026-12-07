"""Exercise py-07: messy numbers.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""


def parse_acres(text: str) -> float:
    """Read acres from text such as "3.75", " 3.75 acres ", "2 ac" or "1,250.5"."""
    raise NotImplementedError("Write parse_acres")


def try_parse(text: str) -> float | None:
    """The number in the text, or None when parse_acres cannot read it."""
    raise NotImplementedError("Write try_parse")


def total_acres(texts: list[str]) -> tuple[float, list[str]]:
    """The total of the readable texts, rounded to two decimals, and the unreadable ones."""
    raise NotImplementedError("Write total_acres")
