"""Exercise py-11: tests that catch bugs.

Write tests for area.py, which sits next to this file. Each test is a function whose name
starts with test_ and that uses assert. Then run:

    pyassist check

It runs your tests against the real area.py and against broken copies of it. Good tests
pass on the real one and fail on every broken copy.
"""

import pytest
from area import acres_to_square_feet, price_per_acre


def test_one_acre_is_43560_square_feet():
    """An example: one acre is 43,560 square feet. Add your own tests below it."""
    assert acres_to_square_feet(1) == 43_560
