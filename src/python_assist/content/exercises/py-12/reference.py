"""Exercise py-12: a parcel report tool. A reference solution.

Try it yourself too: uv run python report.py parcels.csv --zoning R-1
"""

import argparse
import csv
import json
import sys


def summarize(rows: list[dict]) -> dict[str, float]:
    """Total acres for each zoning, rounded to two decimals, zonings in sorted order."""
    totals: dict[str, float] = {}
    for row in rows:
        totals[row["zoning"]] = totals.get(row["zoning"], 0) + float(row["acres"])
    return {zoning: round(totals[zoning], 2) for zoning in sorted(totals)}


def main(argv: list[str] | None = None) -> int:
    """Print a summary of a parcels CSV file; return an exit code."""
    parser = argparse.ArgumentParser(description="Total the acres in a parcels CSV file.")
    parser.add_argument("csv_file", help="a CSV file with parcel_id, acres and zoning columns")
    parser.add_argument("--zoning", help="keep only the parcels with this zoning")
    parser.add_argument("--json", action="store_true", help="print the summary as JSON")
    args = parser.parse_args(argv)
    try:
        with open(args.csv_file, newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    except FileNotFoundError:
        print(f"No such file: {args.csv_file}", file=sys.stderr)
        return 1
    rows = [row for row in rows if args.zoning is None or row["zoning"] == args.zoning]
    summary = summarize(rows)
    if args.json:
        print(json.dumps(summary))
        return 0
    for zoning, acres in summary.items():
        print(f"{zoning}: {acres:.2f} acres")
    print(f"Total: {sum(summary.values()):.2f} acres")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
