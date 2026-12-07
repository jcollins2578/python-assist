"""Exercise pair-01: plan progress.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

from collections.abc import Iterator


def tasks(markdown: str) -> Iterator[tuple[bool, str]]:
    """Yield (done, text) for each checklist line: - [ ] to do, - [x] done."""
    raise NotImplementedError("Write tasks")


def progress(markdown: str) -> tuple[int, int]:
    """(done, total): how many tasks are ticked, out of how many."""
    raise NotImplementedError("Write progress")


def next_task(markdown: str) -> str | None:
    """The text of the first task not yet done, or None when all are done."""
    raise NotImplementedError("Write next_task")
