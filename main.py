"""One-line hot take: the senior move is deleting, not shipping.

Writes the take to /output/entry.txt and echoes it to stdout.
"""

from pathlib import Path

TAKE = "Any AI coding agent that measures itself by lines shipped is a junior with a faster keyboard — the senior move is deleting the file and saying so."

DESTINATION = Path("/output/entry.txt")


def publish_take() -> str:
    """Persist the take, echo it, and hand it back."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(TAKE, encoding="utf-8")  # no trailing newline: byte-identical to the original entry
    print(TAKE)
    return TAKE


if __name__ == "__main__":
    publish_take()
