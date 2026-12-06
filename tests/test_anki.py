from __future__ import annotations

import sqlite3
import zipfile

from python_assist import anki
from python_assist.content import packaged

CONTENT = packaged()


def test_the_cards_build_into_one_package(tmp_path):
    out = tmp_path / "decks" / "python-assist.apkg"
    total = anki.build(CONTENT.decks, out)
    assert total == sum(len(deck.cards) for deck in CONTENT.decks)
    with zipfile.ZipFile(out) as package:
        names = package.namelist()
        assert "collection.anki2" in names
        package.extract("collection.anki2", tmp_path)
    with sqlite3.connect(tmp_path / "collection.anki2") as connection:
        notes = connection.execute("SELECT COUNT(*) FROM notes").fetchone()[0]
    assert notes == total


def test_ids_are_stable_so_reimports_update_cards():
    assert anki.stable_guid("setup", "Q") == anki.stable_guid("setup", "Q")
    assert anki.stable_guid("setup", "Q") != anki.stable_guid("setup", "Another Q")
    assert anki.deck_id("Python Assist::Track 0 Setup") == anki.deck_id(
        "Python Assist::Track 0 Setup"
    )
