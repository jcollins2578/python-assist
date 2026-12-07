"""Exercise pair-05: secrets from the environment. A reference solution."""

import os
from collections.abc import Iterable, Mapping
from pathlib import Path


class MissingSecret(Exception):
    """A secret that is not set. Nothing more is needed here."""


def read_env_file(path: Path) -> dict[str, str]:
    """NAME=value lines from a .env file, as a dictionary."""
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, _, value = line.partition("=")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[name.strip()] = value
    return values


def get_secret(name: str, environ: Mapping[str, str] | None = None) -> str:
    """The value of an environment variable; MissingSecret if it is missing or empty."""
    if environ is None:
        environ = os.environ
    value = environ.get(name, "")
    if not value:
        raise MissingSecret(
            f"{name} is not set: add it to .env and run with uv run --env-file .env"
        )
    return value


def mask(secret: str) -> str:
    """The secret with all but its last four characters hidden."""
    return "****" + secret[-4:] if len(secret) > 8 else "****"


def redact(text: str, secrets: Iterable[str]) -> str:
    """The text with every secret in it replaced by its mask."""
    for secret in sorted(secrets, key=len, reverse=True):
        if secret:
            text = text.replace(secret, mask(secret))
    return text
