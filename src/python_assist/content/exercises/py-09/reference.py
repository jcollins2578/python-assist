"""Exercise py-09: a script with a main function. A reference solution.

Try it yourself too: uv run python acreage.py 1.5 2
"""

import sys


def total(values: list[str]) -> float:
    """The sum of texts such as "1.5" and "2"."""
    return sum(float(value) for value in values)


def main(argv: list[str] | None = None) -> int:
    """Print the total of the acreages given on the command line; return an exit code."""
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("Give one or more acreages, such as: python acreage.py 1.5 2", file=sys.stderr)
        return 2
    try:
        amount = total(argv)
    except ValueError as error:
        print(f"Not a number: {error}", file=sys.stderr)
        return 1
    print(f"Total: {amount:.2f} acres")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
