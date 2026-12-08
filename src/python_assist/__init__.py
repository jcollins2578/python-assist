"""Python Assist: learn Python and Claude Code, explore concepts live, start projects."""

from importlib.metadata import PackageNotFoundError, version

# pyproject.toml holds the version; installing (uv run, uv tool install) records it.
try:
    __version__ = version("python-assist")
except PackageNotFoundError:  # a source folder that was never installed
    __version__ = "unknown"
