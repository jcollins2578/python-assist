"""Your progress, kept in one SQLite file in your data folder."""

from __future__ import annotations

import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from python_assist.paths import home

SCHEMA = """
CREATE TABLE IF NOT EXISTS lesson_done (
    lesson_id TEXT PRIMARY KEY,
    done_at   TEXT NOT NULL
);
"""


def database() -> Path:
    """The progress file: ``progress.db`` in your data folder."""
    return home() / "progress.db"


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(database())
    connection.executescript(SCHEMA)
    return connection


def mark_done(lesson_id: str) -> None:
    """Record a lesson as finished."""
    stamp = datetime.now(UTC).isoformat(timespec="seconds")
    with closing(_connect()) as connection, connection:
        connection.execute(
            "INSERT OR REPLACE INTO lesson_done (lesson_id, done_at) VALUES (?, ?)",
            (lesson_id, stamp),
        )


def mark_not_done(lesson_id: str) -> None:
    """Forget that a lesson was finished."""
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM lesson_done WHERE lesson_id = ?", (lesson_id,))


def done_lessons() -> set[str]:
    """The ids of every lesson you have finished."""
    with closing(_connect()) as connection:
        return {row[0] for row in connection.execute("SELECT lesson_id FROM lesson_done")}
