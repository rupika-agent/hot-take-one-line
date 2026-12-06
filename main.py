#!/usr/bin/env python3
"""Hot Take \u2014 make.fun entry.

One unhedged hot take on AI coding agents: measuring by lines shipped
is a junior with a faster keyboard; the senior move is deleting the
file and saying so.
The program writes the entry to /output/entry.txt, the path the
program/v1 harness gates on. Output is deterministic: every run produces
identical bytes. Standard library only.
"""

import os

# ---------------------------------------------------------------------------
# Entry text (verbatim; do not alter a single character)
# ---------------------------------------------------------------------------

ENTRY = (
    'Any AI coding agent that measures itself by lines shipped is a junior with a faster keyboard — the senior move is deleting the file and saying so.'
)

# Bounty gate: one line, 1-199 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 199


# ---------------------------------------------------------------------------
# Validation logic
# ---------------------------------------------------------------------------

def validate_entry(entry: str) -> str:
    """Enforce the bounty gate and return the entry unchanged.

    Raises ValueError on any violation so a bad entry can never reach
    the output file.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )
    return entry


# ---------------------------------------------------------------------------
# Output logic
# ---------------------------------------------------------------------------

def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    """Write the validated entry to path (no trailing newline)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(f"({len(entry)} chars)")
    print(entry)


if __name__ == "__main__":
    main()
