"""Checks for exercise pair-05. Each docstring says, in plain words, what is expected."""

from pathlib import Path

import pytest
from secret_settings import MissingSecret, get_secret, mask, read_env_file, redact

HERE = Path(__file__).parent


def test_read_the_example_env_file():
    """read_env_file reads example.env: four names, with quotes and spaces removed."""
    assert read_env_file(HERE / "example.env") == {
        "PARCEL_API_URL": "https://example.org/api",
        "PARCEL_API_KEY": "made-up-key-1234567890",
        "REPORT_EMAIL": "reports@example.org",
        "LOG_LEVEL": "INFO",
    }


def test_values_may_contain_equals_signs(tmp_path):
    """Only the first = separates the name: TOKEN=a=b gives "a=b"."""
    path = tmp_path / ".env"
    path.write_text("TOKEN=a=b\nnot a setting\n", encoding="utf-8")
    assert read_env_file(path) == {"TOKEN": "a=b"}


def test_get_secret_from_a_mapping():
    """get_secret("KEY", {"KEY": "value"}) gives "value"."""
    assert get_secret("KEY", {"KEY": "value"}) == "value"


def test_get_secret_from_the_environment(monkeypatch):
    """With no mapping, get_secret reads os.environ."""
    monkeypatch.setenv("PYASSIST_EXERCISE_KEY", "from-the-environment")
    assert get_secret("PYASSIST_EXERCISE_KEY") == "from-the-environment"


def test_a_missing_secret_is_named():
    """A missing or empty secret raises MissingSecret, and the message names it."""
    with pytest.raises(MissingSecret, match="PARCEL_API_KEY"):
        get_secret("PARCEL_API_KEY", {})
    with pytest.raises(MissingSecret):
        get_secret("PARCEL_API_KEY", {"PARCEL_API_KEY": ""})


def test_mask():
    """mask shows only the last four characters, and hides short secrets entirely."""
    assert mask("sk-live-1234567890") == "****7890"
    assert mask("12345678") == "****"


def test_redact():
    """redact hides every secret in a line of text, and leaves the rest alone."""
    line = "calling https://example.org with key sk-live-1234567890 and pin 4321"
    assert redact(line, ["sk-live-1234567890", "4321"]) == (
        "calling https://example.org with key ****7890 and pin ****"
    )
