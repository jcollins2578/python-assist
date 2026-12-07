"""Exercise pair-05: secrets from the environment.

MissingSecret is ready. Replace each `raise NotImplementedError(...)` line with your own
code, save, then run:

    pyassist check
"""

import os
from collections.abc import Iterable, Mapping
from pathlib import Path


class MissingSecret(Exception):
    """A secret that is not set. Nothing more is needed here."""


def read_env_file(path: Path) -> dict[str, str]:
    """NAME=value lines from a .env file, as a dictionary."""
    raise NotImplementedError("Write read_env_file")


def get_secret(name: str, environ: Mapping[str, str] | None = None) -> str:
    """The value of an environment variable; MissingSecret if it is missing or empty."""
    raise NotImplementedError("Write get_secret")


def mask(secret: str) -> str:
    """The secret with all but its last four characters hidden."""
    raise NotImplementedError("Write mask")


def redact(text: str, secrets: Iterable[str]) -> str:
    """The text with every secret in it replaced by its mask."""
    raise NotImplementedError("Write redact")
