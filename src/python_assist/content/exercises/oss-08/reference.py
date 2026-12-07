"""Exercise oss-08: commit messages. A reference solution."""


def subject(message: str) -> str:
    """The first line of a commit message, without spaces at either end."""
    lines = message.strip().splitlines()
    return lines[0].strip() if lines else ""


def problems(message: str) -> list[str]:
    """The problems with a commit message, as sentences; an empty list when it is good."""
    if not message.strip():
        return ["The message is empty."]
    found = []
    first = subject(message)
    if len(first) > 72:
        found.append(f"The subject has {len(first)} characters; keep it to 72.")
    if first.endswith("."):
        found.append("The subject ends with a period; leave it off.")
    if first[0].islower():
        found.append("Start the subject with a capital letter.")
    lines = message.splitlines()
    if len(lines) > 1 and lines[1].strip():
        found.append("Leave a blank line between the subject and the details.")
    return found
