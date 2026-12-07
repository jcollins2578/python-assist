"""Exercise pair-01: plan progress. A reference solution."""

from collections.abc import Iterator


def tasks(markdown: str) -> Iterator[tuple[bool, str]]:
    """Yield (done, text) for each checklist line: - [ ] to do, - [x] done."""
    for line in markdown.splitlines():
        line = line.strip()
        if line[:3] in ("- [", "* [") and line[4:5] == "]" and line[3] in " xX":
            yield line[3] in "xX", line[5:].strip()


def progress(markdown: str) -> tuple[int, int]:
    """(done, total): how many tasks are ticked, out of how many."""
    done = total = 0
    for finished, _ in tasks(markdown):
        total += 1
        done += finished
    return done, total


def next_task(markdown: str) -> str | None:
    """The text of the first task not yet done, or None when all are done."""
    for done, text in tasks(markdown):
        if not done:
            return text
    return None
