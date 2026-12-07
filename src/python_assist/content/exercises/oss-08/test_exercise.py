"""Checks for exercise oss-08. Each docstring says, in plain words, what is expected."""

from commits import problems, subject

GOOD = "Add a --hectares option to the report\n\nIt converts every area before printing."


def test_subject_is_the_first_line():
    """subject gives the first line, stripped: "Add a --hectares option to the report"."""
    assert subject(GOOD) == "Add a --hectares option to the report"
    assert subject("  Fix the total  \n") == "Fix the total"


def test_a_good_message_has_no_problems():
    """A short, capitalized subject, a blank line and details: no problems."""
    assert problems(GOOD) == []
    assert problems("Fix the total") == []


def test_an_empty_message():
    """An empty message, or only spaces, gives one problem that says "empty"."""
    for message in ("", "   \n  "):
        found = problems(message)
        assert len(found) == 1
        assert "empty" in found[0].lower()


def test_a_long_subject():
    """A subject longer than 72 characters gives a problem that mentions 72."""
    found = problems("Add " + "a very long subject " * 5)
    assert any("72" in problem for problem in found)


def test_a_period_and_a_small_letter():
    """The message "fix the total." gives a "period" problem, then a "capital" problem."""
    found = [problem.lower() for problem in problems("fix the total.")]
    assert len(found) == 2
    assert "period" in found[0]
    assert "capital" in found[1]


def test_details_need_a_blank_line_first():
    """Details right under the subject give a "blank line" problem."""
    found = problems("Fix the total\nIt added the acres twice.")
    assert any("blank line" in problem.lower() for problem in found)
