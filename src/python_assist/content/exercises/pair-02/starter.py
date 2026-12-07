"""Exercise pair-02: a retry decorator, tests first.

Read test_retrying.py first: it is the specification. Then replace the
`raise NotImplementedError(...)` line with your own code, save, and run:

    pyassist check
"""

import functools
import time


def retry(times, on=(ConnectionError,), wait=0.0, sleep=time.sleep):
    """Call the decorated function up to `times` times while it raises an error in `on`."""
    raise NotImplementedError("Write retry")
