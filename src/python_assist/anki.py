"""Export the review cards as an Anki package, in the style of learning-lab's decks."""

from __future__ import annotations

import hashlib
import html
from pathlib import Path

import genanki

from python_assist.content import Deck

# A fixed model id keeps the note type stable across rebuilds, and separate from
# learning-lab's "Learning Lab Q/A" note type.
MODEL_ID = 1_784_220_513

MODEL = genanki.Model(
    MODEL_ID,
    "Python Assist Q/A",
    fields=[{"name": "Question"}, {"name": "Answer"}, {"name": "Track"}],
    templates=[
        {
            "name": "Recall",
            "qfmt": '<div class="track">{{Track}}</div><div class="q">{{Question}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="a">{{Answer}}</div>',
        }
    ],
    css="""
.card { font-family: Georgia, serif; font-size: 17px; text-align: left;
        color: #1a1a1a; background: #fdfdfb; padding: 20px; line-height: 1.5; }
.track { font-family: -apple-system, 'Segoe UI', sans-serif; font-size: 11px;
         letter-spacing: .08em; text-transform: uppercase; color: #8a8a8a;
         margin-bottom: 12px; }
.q { font-weight: 600; }
.a { white-space: pre-wrap; font-family: 'Cascadia Mono', Consolas, monospace;
     font-size: 14px; background: #f4f4f0; padding: 12px; border-radius: 4px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 16px 0; }
""",
)


def stable_guid(track: str, question: str) -> str:
    """The same question always gets the same id, so re-importing updates cards in place."""
    return genanki.guid_for(hashlib.sha1(f"{track}|{question}".encode()).hexdigest())


def deck_id(name: str) -> int:
    """A deck id derived from its name, stable across rebuilds."""
    return int(hashlib.sha1(name.encode()).hexdigest()[:8], 16)


def build(decks: tuple[Deck, ...], out: Path) -> int:
    """Write every deck into one .apkg file; return how many cards it holds."""
    anki_decks = []
    total = 0
    for deck in decks:
        anki_deck = genanki.Deck(deck_id(deck.name), deck.name)
        for card in deck.cards:
            # Anki shows fields as HTML, so text such as "<=" must be escaped first.
            anki_deck.add_note(
                genanki.Note(
                    model=MODEL,
                    fields=[html.escape(card.question), html.escape(card.answer), deck.track],
                    guid=stable_guid(deck.track, card.question),
                )
            )
            total += 1
        anki_decks.append(anki_deck)
    out.parent.mkdir(parents=True, exist_ok=True)
    genanki.Package(anki_decks).write_to_file(str(out))
    return total
