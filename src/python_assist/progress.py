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
CREATE TABLE IF NOT EXISTS exercise (
    exercise_id TEXT PRIMARY KEY,
    attempts    INTEGER NOT NULL DEFAULT 0,
    hints_shown INTEGER NOT NULL DEFAULT 0,
    passed_at   TEXT
);
CREATE TABLE IF NOT EXISTS setting (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""


def database() -> Path:
    """The progress file: ``progress.db`` in your data folder."""
    return home() / "progress.db"


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(database())
    connection.executescript(SCHEMA)
    return connection


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


# Lessons ----------------------------------------------------------------------------------


def mark_done(lesson_id: str) -> None:
    """Record a lesson as finished."""
    with closing(_connect()) as connection, connection:
        connection.execute(
            "INSERT OR REPLACE INTO lesson_done (lesson_id, done_at) VALUES (?, ?)",
            (lesson_id, _now()),
        )


def mark_not_done(lesson_id: str) -> None:
    """Forget that a lesson was finished."""
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM lesson_done WHERE lesson_id = ?", (lesson_id,))


def done_lessons() -> set[str]:
    """The ids of every lesson you have finished."""
    with closing(_connect()) as connection:
        return {row[0] for row in connection.execute("SELECT lesson_id FROM lesson_done")}


# Exercises --------------------------------------------------------------------------------


def record_attempt(exercise_id: str, passed: bool) -> None:
    """Count one run of the checks, and remember the first time they all passed."""
    with closing(_connect()) as connection, connection:
        connection.execute(
            "INSERT INTO exercise (exercise_id, attempts) VALUES (?, 1) "
            "ON CONFLICT(exercise_id) DO UPDATE SET attempts = attempts + 1",
            (exercise_id,),
        )
        if passed:
            connection.execute(
                "UPDATE exercise SET passed_at = COALESCE(passed_at, ?) WHERE exercise_id = ?",
                (_now(), exercise_id),
            )


def passed_exercises() -> set[str]:
    """The ids of every exercise whose checks have all passed at least once."""
    with closing(_connect()) as connection:
        rows = connection.execute("SELECT exercise_id FROM exercise WHERE passed_at IS NOT NULL")
        return {row[0] for row in rows}


def attempts(exercise_id: str) -> int:
    """How many times you have run the checks for an exercise."""
    with closing(_connect()) as connection:
        row = connection.execute(
            "SELECT attempts FROM exercise WHERE exercise_id = ?", (exercise_id,)
        ).fetchone()
    return row[0] if row else 0


def hints_shown(exercise_id: str) -> int:
    """How many of an exercise's hints you have seen."""
    with closing(_connect()) as connection:
        row = connection.execute(
            "SELECT hints_shown FROM exercise WHERE exercise_id = ?", (exercise_id,)
        ).fetchone()
    return row[0] if row else 0


def take_hint(exercise_id: str, available: int) -> int:
    """Count one more hint as seen and return how many are seen now, at most ``available``."""
    with closing(_connect()) as connection, connection:
        connection.execute(
            "INSERT INTO exercise (exercise_id) VALUES (?) ON CONFLICT(exercise_id) DO NOTHING",
            (exercise_id,),
        )
        connection.execute(
            "UPDATE exercise SET hints_shown = MIN(hints_shown + 1, ?) WHERE exercise_id = ?",
            (available, exercise_id),
        )
        row = connection.execute(
            "SELECT hints_shown FROM exercise WHERE exercise_id = ?", (exercise_id,)
        ).fetchone()
    return row[0]


# Settings ---------------------------------------------------------------------------------


def set_setting(key: str, value: str) -> None:
    """Remember a small setting, such as the exercise you are working on."""
    with closing(_connect()) as connection, connection:
        connection.execute(
            "INSERT INTO setting (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, value),
        )


def setting(key: str) -> str | None:
    """A remembered setting, or None."""
    with closing(_connect()) as connection:
        row = connection.execute("SELECT value FROM setting WHERE key = ?", (key,)).fetchone()
    return row[0] if row else None
