"""A pytest plugin that writes each check's result to JSON for ``pyassist check``.

pytest loads it with ``-p python_assist.check_plugin``. The report goes to the path in the
``PYASSIST_CHECK_REPORT`` environment variable.
"""

from __future__ import annotations

import json
import os

import pytest

_docs: dict[str, str] = {}
_results: list[dict[str, str]] = []


def _first_lines(text: str, count: int = 4) -> str:
    lines = [line.rstrip() for line in text.strip().splitlines() if line.strip()]
    return "\n".join(lines[:count])


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Remember each check's docstring: it says what is expected, in plain words."""
    for item in items:
        function = getattr(item, "function", None)
        doc = (getattr(function, "__doc__", None) or "").strip()
        _docs[item.nodeid] = " ".join(doc.split())


def pytest_collectreport(report: pytest.CollectReport) -> None:
    """A file that cannot even be imported, such as one with a syntax error."""
    if report.failed:
        _results.append(
            {
                "kind": "collect",
                "name": report.nodeid,
                "doc": "",
                "outcome": "error",
                "message": str(report.longrepr),
            }
        )


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    if report.when != "call" and not (report.when == "setup" and not report.passed):
        return
    message = ""
    if report.failed:
        crash = getattr(report.longrepr, "reprcrash", None)
        message = _first_lines(crash.message if crash else str(report.longrepr))
    outcome = report.outcome if report.when == "call" else "error"
    _results.append(
        {
            "kind": "test",
            "name": report.nodeid.split("::")[-1],
            "doc": _docs.get(report.nodeid, ""),
            "outcome": outcome,
            "message": message,
        }
    )


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    path = os.environ.get("PYASSIST_CHECK_REPORT")
    if path:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump({"exitstatus": int(exitstatus), "results": _results}, handle)
