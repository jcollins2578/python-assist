"""Pick lessons: the next one in your path, or one you name."""

from __future__ import annotations

from python_assist.content import Content, Lesson


def ordered(content: Content) -> list[Lesson]:
    """Every lesson, in curriculum order."""
    return list(content.lessons.values())


def next_lesson(content: Content, done: set[str]) -> Lesson | None:
    """The first lesson you have not finished, or None when all are done."""
    return next((lesson for lesson in ordered(content) if lesson.id not in done), None)


def find(content: Content, name: str) -> Lesson | None:
    """A lesson by id ("setup-02"), by number within the path ("2"), or by words in its title."""
    key = name.strip().lower()
    if key in content.lessons:
        return content.lessons[key]
    every = ordered(content)
    if key.isdigit() and 1 <= int(key) <= len(every):
        return every[int(key) - 1]
    return next((lesson for lesson in every if key in lesson.title.lower()), None)
