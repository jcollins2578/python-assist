from __future__ import annotations

from pathlib import Path

from python_assist import doctor

ROOT = Path(__file__).resolve().parents[1]


def messages(findings: list[doctor.Finding]) -> list[str]:
    return [finding.message for finding in findings]


def test_doctor_passes_on_this_repository():
    findings = doctor.check_project(ROOT)
    assert doctor.fixes(findings) == [], messages(doctor.fixes(findings))


def test_an_empty_folder_needs_the_basics(tmp_path):
    found = messages(doctor.fixes(doctor.check_project(tmp_path)))
    for expected in (
        "no pyproject.toml",
        "no .venv environment",
        "not a git repository",
        "no .gitignore",
        "no tests (tests/test_*.py)",
        "no LICENSE file",
        "no README",
        "no CI workflow",
    ):
        assert expected in found


def test_an_environment_built_on_inkscape_python_needs_fixing(tmp_path):
    venv = tmp_path / ".venv"
    venv.mkdir()
    (venv / "pyvenv.cfg").write_text(
        "home = C:\\Program Files\\Inkscape\\bin\nversion_info = 3.11.9\n", encoding="utf-8"
    )
    finding = next(f for f in doctor.check_project(tmp_path) if "Python" in f.message)
    assert finding.level == doctor.FIX
    assert "Inkscape" in finding.message


def test_a_readme_without_install_gets_a_tip(tmp_path):
    (tmp_path / "README.md").write_text("# Demo\n\nIt does things.\n", encoding="utf-8")
    finding = next(f for f in doctor.check_project(tmp_path) if "README" in f.message)
    assert finding.level == doctor.TIP


def test_machine_checks_run_and_never_count_as_fixes():
    findings = doctor.check_machine()
    assert findings
    assert all(finding.level in {doctor.OK, doctor.TIP} for finding in findings)


def test_pytest_summary_reads_the_last_line():
    output = "....\n6 passed in 0.12s\n"
    assert doctor._pytest_summary(output) == "6 passed in 0.12s"
