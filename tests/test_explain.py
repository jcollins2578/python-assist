from __future__ import annotations

from python_assist.explain import explain


def test_a_plain_traceback():
    text = (
        "Traceback (most recent call last):\n"
        '  File "C:\\work\\demo.py", line 3, in <module>\n'
        '    label = "Parcel " + 12\n'
        'TypeError: can only concatenate str (not "int") to str\n'
    )
    found = explain(text)
    assert found.error == "TypeError"
    assert found.location == "demo.py, line 3"
    assert "text plus a number" in found.advice


def test_pytest_lines_with_e_markers():
    text = (
        'E     File "C:\\work\\units.py", line 1\n'
        "E       def acres_to_square_feet(acres)\n"
        "E                                      ^\n"
        "E   SyntaxError: expected ':'\n"
    )
    found = explain(text)
    assert found.error == "SyntaxError"
    assert found.location == "units.py, line 1"


def test_a_linux_path_gives_the_same_file_name():
    text = (
        "Traceback (most recent call last):\n"
        '  File "/home/runner/work/demo.py", line 7, in <module>\n'
        "    total = subtotal + 5\n"
        "NameError: name 'subtotal' is not defined\n"
    )
    assert explain(text).location == "demo.py, line 7"


def test_a_crash_message_without_location():
    found = explain("NotImplementedError: Write parse_number")
    assert found.error == "NotImplementedError"
    assert found.message == "Write parse_number"
    assert "placeholder" in found.advice


def test_a_dotted_error_name_gets_the_general_advice():
    found = explain("json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)")
    assert found.error == "JSONDecodeError"
    assert "last line" in found.advice


def test_nothing_to_explain():
    assert explain("All good, nothing went wrong.") is None
