"""Exercise cc-10: a hook that guards your files.

Replace each `raise NotImplementedError(...)` line with your own code, add the
`if __name__ == "__main__":` guard at the bottom, save, then run:

    pyassist check
"""

import json
import sys
from pathlib import Path


def deny(reason: str) -> dict:
    """The decision that blocks the planned action, with the reason Claude will see."""
    raise NotImplementedError("Write deny")


def decide(event: dict) -> dict | None:
    """A deny decision for .env edits and recursive deletes; None for everything else."""
    raise NotImplementedError("Write decide")


def main() -> int:
    """Read the event from standard input and print the decision, if there is one."""
    raise NotImplementedError("Write main")
