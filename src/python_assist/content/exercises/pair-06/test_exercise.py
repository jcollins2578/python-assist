"""Checks for exercise pair-06. Each docstring says, in plain words, what is expected.

Your permit_fee is compared with legacy_fees.calc on many inputs: they must always agree.
"""

import ast
import itertools
from pathlib import Path
from typing import get_type_hints

from fees import permit_fee
from legacy_fees import calc

HERE = Path(__file__).parent
ACRES = [0, 0.5, 1, 1.25, 3, 9.99, 10, 10.5, 25, 40, 100]


def disagreements(zonings: list[str], rush: bool) -> list[str]:
    found = []
    for acres, zoning in itertools.product(ACRES, zonings):
        mine, legacy = permit_fee(acres, zoning, rush), calc(acres, zoning, rush)
        if mine != legacy:
            found.append(f"{acres} acres, {zoning}: {mine} instead of {legacy}")
    return found


def test_residential_fees_match():
    """R-1 and R-2 fees match the legacy code for every size."""
    assert disagreements(["R-1", "R-2"], rush=False) == []


def test_commercial_fees_match():
    """C-1 fees match the legacy code for every size."""
    assert disagreements(["C-1"], rush=False) == []


def test_other_fees_match():
    """AG and any other zoning match the legacy code for every size."""
    assert disagreements(["AG", "I-1", ""], rush=False) == []


def test_rush_fees_and_the_cap_match():
    """With rush, and at the 5,000 cap, every zoning matches the legacy code."""
    assert disagreements(["R-1", "C-1", "AG"], rush=True) == []


def test_every_parameter_has_a_hint():
    """permit_fee has type hints on acres, zoning, rush and its return value."""
    assert set(get_type_hints(permit_fee)) == {"acres", "zoning", "rush", "return"}


def test_it_does_not_import_the_legacy_code():
    """fees.py works on its own: it does not import legacy_fees."""
    tree = ast.parse((HERE / "fees.py").read_text(encoding="utf-8"))
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            imported.add(node.module or "")
    assert "legacy_fees" not in imported
