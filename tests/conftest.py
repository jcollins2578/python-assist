from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def isolated_home(tmp_path, monkeypatch):
    """Keep every test's progress and workspace out of the real data folder."""
    home = tmp_path / "pyassist-home"
    monkeypatch.setenv("PYASSIST_HOME", str(home))
    return home
