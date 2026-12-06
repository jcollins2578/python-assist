from __future__ import annotations

import shutil
import sys

import pytest

from python_assist import runner


def test_a_script_that_works(tmp_path):
    script = tmp_path / "hello.py"
    script.write_text('print("hello")\n', encoding="utf-8")
    result = runner.run_once(script)
    assert result.returncode == 0
    assert result.stdout.strip() == "hello"
    assert result.explanation is None


def test_a_script_that_fails_is_explained(tmp_path):
    script = tmp_path / "broken.py"
    script.write_text('label = "Parcel " + 12\n', encoding="utf-8")
    result = runner.run_once(script)
    assert result.returncode != 0
    assert result.explanation.error == "TypeError"
    assert result.explanation.location == "broken.py, line 1"


def test_an_endless_script_is_stopped(tmp_path):
    script = tmp_path / "endless.py"
    script.write_text("while True:\n    pass\n", encoding="utf-8")
    result = runner.run_once(script, timeout=3)
    assert result.timed_out


def test_a_loose_script_runs_with_this_python(tmp_path):
    script = tmp_path / "loose.py"
    script.write_text("pass\n", encoding="utf-8")
    command, cwd = runner.command_for(script)
    assert command[0] == sys.executable
    assert cwd == tmp_path.resolve()


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv on PATH")
def test_a_script_inside_a_project_runs_through_uv(tmp_path):
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "demo"\n', encoding="utf-8")
    script = tmp_path / "src" / "demo.py"
    script.parent.mkdir()
    script.write_text("pass\n", encoding="utf-8")
    command, cwd = runner.command_for(script)
    assert command[1:3] == ["run", "python"]
    assert cwd == tmp_path.resolve()


def test_watch_runs_once_then_again_for_each_save(tmp_path):
    script = tmp_path / "count.py"
    script.write_text('print("run")\n', encoding="utf-8")
    results = []
    runner.watch(script, results.append, changes=[{"first save"}, {"second save"}])
    assert len(results) == 3
    assert all(result.returncode == 0 for result in results)
