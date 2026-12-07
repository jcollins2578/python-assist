"""Exercise pair-02: a retry decorator, tests first. A reference solution."""

import functools
import time


def retry(times, on=(ConnectionError,), wait=0.0, sleep=time.sleep):
    """Call the decorated function up to `times` times while it raises an error in `on`."""
    if times < 1:
        raise ValueError(f"times must be at least 1, not {times}")

    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except on:
                    if attempt == times:
                        raise
                    sleep(wait)

        return wrapper

    return decorator
