"""Exercise py-12: a parcel report tool.

Replace each `raise NotImplementedError(...)` line with your own code, add the
`if __name__ == "__main__":` guard at the bottom, save, then run:

    pyassist check

Try it yourself too: uv run python report.py parcels.csv --zoning R-1
"""

import argparse
import csv
import json
import sys


def summarize(rows: list[dict]) -> dict[str, float]:
    """Total acres for each zoning, rounded to two decimals, zonings in sorted order."""
    raise NotImplementedError("Write summarize")


def main(argv: list[str] | None = None) -> int:
    """Print a summary of a parcels CSV file; return an exit code."""
    raise NotImplementedError("Write main")
