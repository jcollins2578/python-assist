"""Exercise oss-01: project and package names. A reference solution."""

import re


def is_valid(name: str) -> bool:
    """True for a valid project name, such as parcel-tools."""
    return re.fullmatch(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?", name) is not None


def normalize(name: str) -> str:
    """The form used to compare project names: Parcel_Tools gives parcel-tools."""
    return re.sub(r"[-_.]+", "-", name).lower()


def import_name(name: str) -> str:
    """The package's folder name in src: parcel-tools gives parcel_tools."""
    return re.sub(r"[-_.]+", "_", name).lower()
