from __future__ import annotations

from python_assist import search
from python_assist.content import packaged

COMMANDS = packaged().commands


def ids(query: str, **kwargs) -> list[str]:
    return [match.command.id for match in search.search(query, COMMANDS, **kwargs)]


def test_gate_pick_up_where_i_left_off():
    found = ids("pick up where I left off", limit=5)
    assert {"claude-continue", "claude-resume", "slash-resume"} <= set(found)


def test_exact_command_name_ranks_first():
    assert ids("/rewind")[0] == "slash-rewind"
    assert ids("claude -c")[0] == "claude-continue"
    assert ids("git status")[0] == "git-status"


def test_plain_words_find_the_right_tool():
    assert "slash-rewind" in ids("undo what Claude just changed", limit=3)
    assert "uv-add" in ids("install a package in my project", limit=3)
    assert "ps-set-location" in ids("change folder", limit=3)


def test_continue_is_the_first_answer_to_picking_up():
    assert ids("pick up where I left off")[0] == "claude-continue"


def test_weak_matches_are_dropped():
    found = ids("pick up where I left off")
    assert "slash-compact" not in found
    assert "claude-version" not in found


def test_tool_filter_keeps_one_tool():
    assert all(found.startswith("git-") for found in ids("save my work", tool="git"))


def test_nonsense_finds_nothing():
    assert ids("zzzz qqqq") == []


def test_stem_matches_word_forms():
    assert search.stem("resuming") == search.stem("resume") == search.stem("resumed")
    assert search.stem("branches") == search.stem("branch")
