"""Exercise py-09: a script with a main function.

Replace each `raise NotImplementedError(...)` line with your own code, add the
`if __name__ == "__main__":` guard at the bottom, save, then run:

    pyassist check

Try it yourself too: uv run python acreage.py 1.5 2
"""

import sys


def total(values: list[str]) -> float:
    """The sum of texts such as "1.5" and "2"."""
    raise NotImplementedError("Write total")


def main(argv: list[str] | None = None) -> int:
    """Print the total of the acreages given on the command line; return an exit code."""
    raise NotImplementedError("Write main")
