"""The specification for exercise pair-02. Read every test before you write the decorator.

Each docstring says, in plain words, what is expected.
"""

import pytest
from retrying import retry


def flaky(failures: int, error: type[Exception] = ConnectionError):
    """A function that raises `error` the first `failures` times, then returns "done"."""
    attempts = []

    def download(name: str = "parcels.csv") -> str:
        """Download a file."""
        attempts.append(name)
        if len(attempts) <= failures:
            raise error("no answer")
        return "done"

    return download, attempts


def test_it_returns_what_the_function_returns():
    """A function that works the first time is called once, and its result comes back."""
    download, attempts = flaky(failures=0)
    assert retry(times=3)(download)("a.csv") == "done"
    assert attempts == ["a.csv"]


def test_it_tries_again_after_a_connection_error():
    """With times=3, a function that fails twice works on the third try."""
    download, attempts = flaky(failures=2)
    assert retry(times=3)(download)() == "done"
    assert len(attempts) == 3


def test_it_gives_up_after_times_tries():
    """With times=3, a function that keeps failing is tried 3 times, then its error is raised."""
    download, attempts = flaky(failures=10)
    with pytest.raises(ConnectionError):
        retry(times=3)(download)()
    assert len(attempts) == 3


def test_other_errors_are_not_retried():
    """An error that is not in `on`, such as ValueError, is raised at once, after one try."""
    download, attempts = flaky(failures=1, error=ValueError)
    with pytest.raises(ValueError):
        retry(times=3)(download)()
    assert len(attempts) == 1


def test_on_chooses_the_errors():
    """retry(times=2, on=(TimeoutError,)) retries TimeoutError."""
    download, attempts = flaky(failures=1, error=TimeoutError)
    assert retry(times=2, on=(TimeoutError,))(download)() == "done"


def test_it_waits_between_tries_only():
    """It calls sleep(wait) between tries, never after the last: 3 tries, 2 waits."""
    waits = []
    download, _ = flaky(failures=10)
    with pytest.raises(ConnectionError):
        retry(times=3, wait=0.5, sleep=waits.append)(download)()
    assert waits == [0.5, 0.5]


def test_it_keeps_the_name_and_docstring():
    """The decorated function keeps its name, download, and its docstring."""
    download, _ = flaky(failures=0)
    decorated = retry(times=2)(download)
    assert decorated.__name__ == "download"
    assert decorated.__doc__ == "Download a file."


def test_times_must_be_at_least_one():
    """retry(times=0) raises ValueError straight away, before any function is decorated."""
    with pytest.raises(ValueError):
        retry(times=0)
