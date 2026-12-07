"""Exercise oss-01: project and package names.

Replace each `raise NotImplementedError(...)` line with your own code, save, then run:

    pyassist check
"""

import re


def is_valid(name: str) -> bool:
    """True for a valid project name, such as parcel-tools."""
    raise NotImplementedError("Write is_valid")


def normalize(name: str) -> str:
    """The form used to compare project names: Parcel_Tools gives parcel-tools."""
    raise NotImplementedError("Write normalize")


def import_name(name: str) -> str:
    """The package's folder name in src: parcel-tools gives parcel_tools."""
    raise NotImplementedError("Write import_name")
