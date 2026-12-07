"""Exercise cc-05: CLAUDE.md imports.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import re


def imports(text: str) -> list[str]:
    """The @path imports in a CLAUDE.md, in order, skipping any inside code."""
    raise NotImplementedError("Write imports")


def too_long(text: str, limit: int = 200) -> bool:
    """True when the text has more lines than limit."""
    raise NotImplementedError("Write too_long")
