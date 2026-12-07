"""Load and check the packaged content: commands, curriculum, lessons, notebooks,
exercises and review cards."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import yaml

from python_assist.paths import content_dir

TOOLS = frozenset(
    {
        "claude-code",
        "python",
        "uv",
        "git",
        "gh",
        "powershell",
        "marimo",
        "ruff",
        "pytest",
        "vscode",
        "qgis",
        "gdal",
    }
)
KINDS = frozenset({"cli", "flag", "slash", "shortcut", "desktop", "command"})
SURFACES = frozenset({"terminal", "desktop"})
REQUIRED = (
    "id",
    "tool",
    "kind",
    "syntax",
    "summary",
    "example",
    "where",
    "tags",
    "source",
    "checked",
)
EXERCISE_FIELDS = ("id", "title", "lesson", "module", "task", "hints")
EXERCISE_FILES = ("starter.py", "reference.py", "test_exercise.py")


class ContentError(ValueError):
    """A content file is missing something or points at something that does not exist."""


@dataclass(frozen=True)
class Command:
    """One command, flag, slash command or shortcut that ``pyassist how`` can find."""

    id: str
    tool: str
    kind: str
    syntax: str
    summary: str
    example: str
    where: tuple[str, ...]
    tags: tuple[str, ...]
    source: str
    checked: str
    aliases: tuple[str, ...] = ()
    details: str = ""
    lesson: str = ""


@dataclass(frozen=True)
class Lesson:
    """A Markdown lesson with TOML front matter."""

    id: str
    track: str
    title: str
    minutes: int
    commands: tuple[str, ...]
    body: str
    notebooks: tuple[str, ...] = ()
    exercise: str = ""


@dataclass(frozen=True)
class Notebook:
    """A marimo notebook that explores one Python concept."""

    id: str
    title: str
    group: str
    summary: str
    path: Path


@dataclass(frozen=True)
class Exercise:
    """A small program you write, checked by tests."""

    id: str
    title: str
    lesson: str
    notebook: str
    module: str
    task: str
    hints: tuple[str, ...]
    folder: Path
    # Files the checks need next to your code, such as a module your tests import. Like the
    # checks, they belong to the course and are copied again each time.
    support: tuple[str, ...] = ()

    @property
    def starter(self) -> Path:
        return self.folder / "starter.py"

    @property
    def reference(self) -> Path:
        return self.folder / "reference.py"

    @property
    def tests(self) -> Path:
        return self.folder / "test_exercise.py"

    @property
    def test_name(self) -> str:
        """What the checks are called in your copy: ``test_units.py`` for ``units.py``."""
        return f"test_{Path(self.module).stem}.py"


@dataclass(frozen=True)
class Card:
    """One review card."""

    question: str
    answer: str


@dataclass(frozen=True)
class Deck:
    """The review cards for one track."""

    track: str
    name: str
    cards: tuple[Card, ...]


@dataclass(frozen=True)
class Track:
    """A numbered sequence of lessons."""

    id: str
    number: int
    title: str
    lessons: tuple[str, ...]


@dataclass(frozen=True)
class Content:
    """Everything Python Assist teaches, loaded and cross-checked."""

    commands: tuple[Command, ...]
    tracks: tuple[Track, ...]
    lessons: dict[str, Lesson]
    notebooks: tuple[Notebook, ...]
    exercises: dict[str, Exercise]
    decks: tuple[Deck, ...]

    def command(self, command_id: str) -> Command | None:
        return next((c for c in self.commands if c.id == command_id), None)

    def track_of(self, lesson: Lesson) -> Track | None:
        return next((t for t in self.tracks if t.id == lesson.track), None)


def _read_toml(path: Path) -> dict[str, Any]:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def parse_command(raw: dict[str, Any], origin: str) -> Command:
    """Turn one ``[[command]]`` table into a Command, or explain what is wrong with it."""
    name = raw.get("id", "?")
    missing = [key for key in REQUIRED if not raw.get(key)]
    if missing:
        raise ContentError(f"{origin}: command {name!r} is missing {', '.join(missing)}")
    if raw["tool"] not in TOOLS:
        raise ContentError(f"{origin}: command {name!r} has an unknown tool {raw['tool']!r}")
    if raw["kind"] not in KINDS:
        raise ContentError(f"{origin}: command {name!r} has an unknown kind {raw['kind']!r}")
    unknown = set(raw["where"]) - SURFACES
    if unknown:
        raise ContentError(f"{origin}: command {name!r} has unknown places {sorted(unknown)}")
    return Command(
        id=raw["id"],
        tool=raw["tool"],
        kind=raw["kind"],
        syntax=raw["syntax"],
        summary=raw["summary"],
        example=raw["example"],
        where=tuple(raw["where"]),
        tags=tuple(raw["tags"]),
        source=raw["source"],
        checked=str(raw["checked"]),
        aliases=tuple(raw.get("aliases", ())),
        details=raw.get("details", ""),
        lesson=raw.get("lesson", ""),
    )


def load_commands(folder: Path) -> list[Command]:
    """Read every ``*.toml`` file in a folder of command entries."""
    commands: list[Command] = []
    seen: dict[str, str] = {}
    for path in sorted(folder.glob("*.toml")):
        for raw in _read_toml(path).get("command", []):
            command = parse_command(raw, path.name)
            if command.id in seen:
                raise ContentError(
                    f"{path.name}: duplicate command id {command.id!r} (also in {seen[command.id]})"
                )
            seen[command.id] = path.name
            commands.append(command)
    return commands


def parse_lesson(path: Path) -> Lesson:
    """Read a lesson: TOML front matter between ``+++`` lines, then Markdown."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        raise ContentError(f"{path.name}: a lesson starts with TOML front matter between +++ lines")
    _, front, body = text.split("+++", 2)
    meta = tomllib.loads(front)
    missing = [key for key in ("id", "track", "title", "minutes") if key not in meta]
    if missing:
        raise ContentError(f"{path.name}: front matter is missing {', '.join(missing)}")
    if meta["id"] != path.stem:
        raise ContentError(f"{path.name}: id {meta['id']!r} must match the file name")
    return Lesson(
        id=meta["id"],
        track=meta["track"],
        title=meta["title"],
        minutes=int(meta["minutes"]),
        commands=tuple(meta.get("commands", ())),
        body=body.strip() + "\n",
        notebooks=tuple(meta.get("notebooks", ())),
        exercise=meta.get("exercise", ""),
    )


def load_exercises(folder: Path) -> dict[str, Exercise]:
    """Read every ``exercises/<id>/exercise.toml`` and check its files are there."""
    exercises: dict[str, Exercise] = {}
    if not folder.exists():
        return exercises
    for spec in sorted(folder.glob("*/exercise.toml")):
        origin = f"exercises/{spec.parent.name}"
        raw = _read_toml(spec)
        missing = [key for key in EXERCISE_FIELDS if not raw.get(key)]
        if missing:
            raise ContentError(f"{origin}: exercise.toml is missing {', '.join(missing)}")
        if raw["id"] != spec.parent.name:
            raise ContentError(f"{origin}: id {raw['id']!r} must match the folder name")
        if len(raw["hints"]) < 2:
            raise ContentError(f"{origin}: give at least two hints")
        support = tuple(raw.get("support", ()))
        for name in (*EXERCISE_FILES, *support):
            if not (spec.parent / name).exists():
                raise ContentError(f"{origin}: {name} is missing")
        if raw["module"] in support:
            raise ContentError(f"{origin}: the module you edit cannot also be a support file")
        exercises[raw["id"]] = Exercise(
            id=raw["id"],
            title=raw["title"],
            lesson=raw["lesson"],
            notebook=raw.get("notebook", ""),
            module=raw["module"],
            task=raw["task"].strip(),
            hints=tuple(raw["hints"]),
            folder=spec.parent,
            support=support,
        )
    return exercises


def load_decks(folder: Path) -> tuple[Deck, ...]:
    """Read every ``cards/*.yml`` file of review cards."""
    decks: list[Deck] = []
    if not folder.exists():
        return ()
    for path in sorted(folder.glob("*.yml")):
        origin = f"cards/{path.name}"
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not raw.get("track") or not raw.get("deck"):
            raise ContentError(f"{origin}: needs a track and a deck name")
        cards: list[Card] = []
        seen: set[str] = set()
        for number, item in enumerate(raw.get("cards", []), start=1):
            question = str(item.get("q", "")).strip()
            answer = str(item.get("a", "")).strip()
            if not question or not answer:
                raise ContentError(f"{origin}: card {number} needs both q and a")
            if question in seen:
                raise ContentError(f"{origin}: card {number} repeats an earlier question")
            seen.add(question)
            cards.append(Card(question=question, answer=answer))
        decks.append(Deck(track=raw["track"], name=raw["deck"], cards=tuple(cards)))
    return tuple(decks)


def load(root: Path | None = None) -> Content:
    """Load the content under ``root`` and check that every reference resolves."""
    root = root or content_dir()
    commands = load_commands(root / "commands")
    curriculum = _read_toml(root / "curriculum.toml")

    tracks = tuple(
        Track(
            id=raw["id"],
            number=int(raw["number"]),
            title=raw["title"],
            lessons=tuple(raw.get("lessons", ())),
        )
        for raw in curriculum.get("track", [])
    )

    lessons: dict[str, Lesson] = {}
    for track in tracks:
        for lesson_id in track.lessons:
            path = root / "lessons" / f"{lesson_id}.md"
            if not path.exists():
                raise ContentError(
                    f"curriculum.toml lists {lesson_id!r}, but {path.name} is missing"
                )
            lesson = parse_lesson(path)
            if lesson.track != track.id:
                raise ContentError(f"{path.name}: track {lesson.track!r} should be {track.id!r}")
            lessons[lesson_id] = lesson
    lesson_folder = root / "lessons"
    if lesson_folder.exists():
        for path in lesson_folder.glob("*.md"):
            if path.stem not in lessons:
                raise ContentError(f"lessons/{path.name} is not listed in curriculum.toml")

    notebooks = tuple(
        Notebook(
            id=raw["id"],
            title=raw["title"],
            group=raw["group"],
            summary=raw["summary"],
            path=root / raw["file"],
        )
        for raw in curriculum.get("notebook", [])
    )
    for notebook in notebooks:
        if not notebook.path.exists():
            raise ContentError(
                f"curriculum.toml lists notebook {notebook.path.name}, which is missing"
            )

    exercises = load_exercises(root / "exercises")
    decks = load_decks(root / "cards")

    known = {c.id for c in commands}
    notebook_ids = {n.id for n in notebooks}
    for lesson in lessons.values():
        for command_id in lesson.commands:
            if command_id not in known:
                raise ContentError(f"lesson {lesson.id} lists unknown command {command_id!r}")
        for notebook_id in lesson.notebooks:
            if notebook_id not in notebook_ids:
                raise ContentError(f"lesson {lesson.id} lists unknown notebook {notebook_id!r}")
        if lesson.exercise and lesson.exercise not in exercises:
            raise ContentError(f"lesson {lesson.id} lists unknown exercise {lesson.exercise!r}")
    for command in commands:
        if command.lesson and command.lesson not in lessons:
            raise ContentError(f"command {command.id} points at unknown lesson {command.lesson!r}")
    for exercise in exercises.values():
        if exercise.lesson not in lessons:
            raise ContentError(
                f"exercise {exercise.id} points at unknown lesson {exercise.lesson!r}"
            )
        if lessons[exercise.lesson].exercise != exercise.id:
            raise ContentError(f"lesson {exercise.lesson} does not list exercise {exercise.id}")
        if exercise.notebook and exercise.notebook not in notebook_ids:
            raise ContentError(f"exercise {exercise.id} points at unknown notebook")
    track_ids = {t.id for t in tracks}
    for deck in decks:
        if deck.track not in track_ids:
            raise ContentError(f"the deck {deck.name!r} names an unknown track {deck.track!r}")

    return Content(
        commands=tuple(commands),
        tracks=tracks,
        lessons=lessons,
        notebooks=notebooks,
        exercises=exercises,
        decks=decks,
    )


@cache
def packaged() -> Content:
    """The content shipped with Python Assist, loaded once per run."""
    return load()
