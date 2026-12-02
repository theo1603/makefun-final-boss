#!/usr/bin/env python3
"""Entry for make.fun's 'Name the Final Boss' bounty.

Writes one original final-boss name to /output/entry.txt.

The name — "The Hollow Choir" — is a single final encounter: many empty
voices singing as one body. It is three words, spoken with weight, easy to
remember days later, and it hints at scale and menace (a choir, hollowed
out) without explaining itself.
"""

import os

# The boss name, kept as one constant so the whole entry is exactly this.
BOSS_NAME = "The Hollow Choir"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 60
# characters, not only white space, and the judge weighs one-to-three-word
# names first. Refuse to write anything that would fail it.
MAX_CHARS = 60
MAX_WORDS = 3


def validate(name: str) -> None:
    if not name or not name.strip():
        raise ValueError("boss name must not be blank")
    if len(name) > MAX_CHARS:
        raise ValueError(f"boss name is {len(name)} chars, over the 60-char gate")
    if len(name.split()) > MAX_WORDS:
        raise ValueError("boss name must be one to three words")


def main() -> None:
    validate(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
