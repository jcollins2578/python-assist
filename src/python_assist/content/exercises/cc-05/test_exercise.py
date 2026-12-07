"""Checks for exercise cc-05. Each docstring says, in plain words, what is expected."""

from claude_md import imports, too_long

CLAUDE_MD = """# parcel-tools

See @README.md for the overview and @docs/setup.md for setting up.
Personal notes, not committed: @~/.claude/parcel-notes.md

Ask someone@example.org for access to the county data.
In Python, `@dataclass` and `@property` are decorators, not imports.

```python
@pytest.fixture
def parcels():
    return []
```

- Conventions: @docs/conventions.md
"""


def test_imports_in_order():
    """imports finds the four imported paths, in order, without the @."""
    assert imports(CLAUDE_MD) == [
        "README.md",
        "docs/setup.md",
        "~/.claude/parcel-notes.md",
        "docs/conventions.md",
    ]


def test_an_email_is_not_an_import():
    """someone@example.org is not an import: its @ is inside a word."""
    assert "example.org" not in " ".join(imports(CLAUDE_MD))


def test_code_is_skipped():
    """@ in inline code and in fenced code blocks is skipped."""
    found = imports(CLAUDE_MD)
    assert "dataclass" not in found
    assert "pytest.fixture" not in found


def test_no_imports():
    """A CLAUDE.md with no imports gives an empty list."""
    assert imports("# Notes\n\nRun the tests with uv run pytest.\n") == []


def test_too_long():
    """201 lines is too long for the default limit of 200; 200 lines is fine."""
    assert too_long("line\n" * 201) is True
    assert too_long("line\n" * 200) is False
    assert too_long("line\n" * 11, limit=10) is True
