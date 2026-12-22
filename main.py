#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree.

Gag choice: the gift tag is written by the smoke alarm, the one
witness nobody thinks to silence. It saw Dad's turkey disaster,
and the scarf under the tree is not generosity but hush money --
a tiny blackmail note disguised as Christmas cheer. The deadpan
"To:/From:" format makes the absurd sender land instantly, and
the final "Merry Christmas." keeps it warm instead of mean.
"""

import os

ENTRY = "To: Dad. From: The smoke alarm. I saw what you did to the turkey. This scarf is hush money. Merry Christmas."

MAX_LENGTH = 120


def validate(text: str) -> str:
    """Return *text* if it is a valid entry, else raise ValueError.

    Valid means non-empty, at most 120 characters, exactly one line.
    """
    if not text.strip():
        raise ValueError("entry must be non-empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters: {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    """Validate the entry and write it, with no trailing newline."""
    entry = validate(ENTRY)
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
