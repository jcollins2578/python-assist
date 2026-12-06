"""Rank command entries against a question asked in plain words."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass

from python_assist.content import Command

STOPWORDS = frozenset(
    "a an the i im me my mine we our you your to of in on at for and or is it its do does did "
    "how what where which who when why with from this that these those can could would should "
    "want need please some get be am are was were will just into about there here".split()
)

# Words people use for the same idea, written plainly; they are stemmed below.
RAW_SYNONYMS: dict[str, tuple[str, ...]] = {
    "undo": ("rewind", "revert", "restore", "checkpoint", "discard"),
    "revert": ("undo", "rewind", "restore"),
    "rewind": ("undo", "checkpoint"),
    "resume": ("continue", "previous", "last"),
    "continue": ("resume", "last"),
    "delete": ("remove", "uninstall"),
    "remove": ("delete",),
    "install": ("add", "setup"),
    "add": ("install",),
    "folder": ("directory", "dir"),
    "directory": ("folder", "dir"),
    "cost": ("usage", "limit"),
    "usage": ("cost", "limit"),
    "run": ("start", "launch", "execute"),
    "start": ("run", "launch", "new"),
    "save": ("commit",),
    "commit": ("save",),
    "upload": ("push",),
    "push": ("upload",),
    "download": ("clone", "pull"),
    "test": ("pytest",),
    "error": ("bug", "fail", "fix"),
    "permission": ("allow", "approve"),
}

TOKEN = re.compile(r"[/-]{0,2}[a-z0-9][a-z0-9._-]*")
_SPACES = re.compile(r"\s+")


def stem(word: str) -> str:
    """A rough English stem, enough to match "resuming" with "resume"."""
    if len(word) <= 3:
        return word
    for suffix in ("ing", "ies", "ed", "es", "s", "e"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


SYNONYMS: dict[str, tuple[str, ...]] = {
    stem(word): tuple(stem(other) for other in others) for word, others in RAW_SYNONYMS.items()
}


def tokens(text: str) -> list[str]:
    """Split text into stems, dropping filler words but keeping flags like ``-c``."""
    out: list[str] = []
    for raw in TOKEN.findall(text.lower()):
        token = raw.rstrip("._-")
        bare = token.lstrip("/-")
        if not bare:
            continue
        if bare not in STOPWORDS:
            out.append(stem(bare))
        if token != bare:
            out.append(token)
    return out


def normalize(text: str) -> str:
    """Lowercase, straighten quotes and collapse spaces, for whole-phrase comparison."""
    text = text.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    text = text.strip().strip("'\"")
    return _SPACES.sub(" ", text)


@dataclass(frozen=True)
class Match:
    """A command and how well it answers the question."""

    command: Command
    score: float


FIELD_WEIGHTS: tuple[tuple[str, float], ...] = (
    ("syntax", 4.0),
    ("aliases", 4.0),
    ("tags", 3.0),
    ("summary", 2.0),
    ("details", 1.0),
    ("tool", 1.0),
)


def _field_text(command: Command, field: str) -> str:
    value = getattr(command, field)
    return " ".join(value) if isinstance(value, tuple) else value


def _query_weights(query: str) -> dict[str, float]:
    weights: dict[str, float] = {}
    for token in tokens(query):
        weights[token] = 1.0
    for token in list(weights):
        for synonym in SYNONYMS.get(token, ()):
            weights.setdefault(synonym, 0.5)
    return weights


def score(command: Command, query: str) -> float:
    """How well one command answers the question; 0 means not at all."""
    phrase = normalize(query)
    total = 0.0
    names = {normalize(command.syntax), *(normalize(a) for a in command.aliases)}
    if phrase in names:
        total += 50.0
    for tag in command.tags:
        tag_text = normalize(tag)
        if tag_text == phrase:
            total += 20.0
        elif tag_text in phrase or (len(phrase) >= 6 and phrase in tag_text):
            total += 8.0
    weights = _query_weights(query)
    for field, field_weight in FIELD_WEIGHTS:
        field_tokens = set(tokens(_field_text(command, field)))
        total += field_weight * sum(w for token, w in weights.items() if token in field_tokens)
    return total


def search(
    query: str,
    commands: Iterable[Command],
    limit: int = 6,
    tool: str | None = None,
    min_ratio: float = 0.35,
) -> list[Match]:
    """The best matches for a question, best first.

    Matches scoring below ``min_ratio`` of the best one are dropped: they share only a
    stray word with the question.
    """
    matches = []
    for command in commands:
        if tool and command.tool != tool:
            continue
        value = score(command, query)
        if value > 0:
            matches.append(Match(command, value))
    if not matches:
        return []
    matches.sort(key=lambda m: (-m.score, m.command.id))
    floor = matches[0].score * min_ratio
    return [match for match in matches if match.score >= floor][:limit]
