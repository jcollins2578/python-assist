"""Exercise pair-03: review a diff. A reference solution."""

import re
from enum import StrEnum

SECRET = re.compile(r"(api_key|password|secret|token)\s*=\s*['\"]", re.IGNORECASE)


class Problem(StrEnum):
    BREAKPOINT = "breakpoint() left in"
    PRINT = "print() left in"
    SECRET = "a secret in the code"


def added_lines(diff: str) -> list[tuple[str, int, str]]:
    """(path, line number in the new file, text) for every added line."""
    found = []
    path = ""
    number = 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[4:].removeprefix("b/")
        elif line.startswith("@@"):
            number = int(line.split("+")[1].split(",")[0].split()[0])
        elif line.startswith("+"):
            found.append((path, number, line[1:]))
            number += 1
        elif line.startswith(" "):
            number += 1
    return found


def review(diff: str) -> list[str]:
    """Each problem in the added lines, written as path:line: problem."""
    report = []
    for path, number, text in added_lines(diff):
        problems = []
        if "breakpoint()" in text:
            problems.append(Problem.BREAKPOINT)
        if "print(" in text:
            problems.append(Problem.PRINT)
        if SECRET.search(text):
            problems.append(Problem.SECRET)
        report += [f"{path}:{number}: {problem}" for problem in problems]
    return report
