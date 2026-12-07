"""Exercise py-07: messy numbers. A reference solution."""


def parse_acres(text: str) -> float:
    """Read acres from text such as "3.75", " 3.75 acres ", "2 ac" or "1,250.5"."""
    cleaned = text.strip().lower().removesuffix("acres").removesuffix("ac")
    cleaned = cleaned.replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        raise ValueError(f"not a number of acres: {text!r}") from None


def try_parse(text: str) -> float | None:
    """The number in the text, or None when parse_acres cannot read it."""
    try:
        return parse_acres(text)
    except ValueError:
        return None


def total_acres(texts: list[str]) -> tuple[float, list[str]]:
    """The total of the readable texts, rounded to two decimals, and the unreadable ones."""
    total = 0.0
    unreadable = []
    for text in texts:
        value = try_parse(text)
        if value is None:
            unreadable.append(text)
        else:
            total += value
    return round(total, 2), unreadable
