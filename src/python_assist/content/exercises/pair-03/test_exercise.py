"""Checks for exercise pair-03. Each docstring says, in plain words, what is expected."""

from enum import StrEnum

from review import Problem, added_lines, review

DIFF = """diff --git a/src/parcel_tools/report.py b/src/parcel_tools/report.py
index 3f2a1c4..8b9d0e2 100644
--- a/src/parcel_tools/report.py
+++ b/src/parcel_tools/report.py
@@ -10,4 +10,6 @@ def summarize(rows):
     totals = {}
-    for row in rows:
+    for row in rows:
+        breakpoint()
         totals[row["zoning"]] = totals.get(row["zoning"], 0) + row["acres"]
+    print(totals)
     return totals
diff --git a/src/parcel_tools/settings.py b/src/parcel_tools/settings.py
index 1111111..2222222 100644
--- a/src/parcel_tools/settings.py
+++ b/src/parcel_tools/settings.py
@@ -1,2 +1,3 @@
 BASE_URL = "https://example.org/api"
+API_KEY = "sk-live-1234567890"
 TIMEOUT = 10
"""

REPORT = "src/parcel_tools/report.py"
SETTINGS = "src/parcel_tools/settings.py"


def test_problem_is_a_str_enum():
    """Problem is a StrEnum with the three problems and their texts."""
    assert issubclass(Problem, StrEnum)
    assert Problem.BREAKPOINT == "breakpoint() left in"
    assert Problem.PRINT == "print() left in"
    assert Problem.SECRET == "a secret in the code"


def test_added_lines_with_their_new_line_numbers():
    """added_lines finds the four added lines, numbered as in the new files."""
    assert added_lines(DIFF) == [
        (REPORT, 11, "    for row in rows:"),
        (REPORT, 12, "        breakpoint()"),
        (REPORT, 14, "    print(totals)"),
        (SETTINGS, 2, 'API_KEY = "sk-live-1234567890"'),
    ]


def test_review_reports_each_problem():
    """review reports the breakpoint, the print and the secret, with path and line."""
    assert review(DIFF) == [
        f"{REPORT}:12: breakpoint() left in",
        f"{REPORT}:14: print() left in",
        f"{SETTINGS}:2: a secret in the code",
    ]


def test_a_clean_diff_has_no_problems():
    """A diff that adds ordinary code gives no problems."""
    clean = "+++ b/a.py\n@@ -1,1 +1,2 @@\n x = 1\n+y = x + 1\n"
    assert review(clean) == []
    assert added_lines(clean) == [("a.py", 2, "y = x + 1")]


def test_secrets_in_any_case_but_only_with_a_quoted_value():
    """password = 'x' is a secret; Password = get_password() is not."""
    diff = "+++ b/a.py\n@@ -0,0 +1,2 @@\n+password = 'hunter2'\n+Password = get_password()\n"
    assert review(diff) == ["a.py:1: a secret in the code"]
