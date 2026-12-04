#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged (make.fun).

Writes a single original sentence — a funny excuse for arriving late
to a meeting — to /output/entry.txt.

Deterministic: no input, no network, no randomness.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a film crew mistook me for an extra, "
    "dressed me as a Victorian chimney sweep, and wouldn't give my "
    "shoes back until I'd finished the scene."
)


def self_check(entry: str) -> None:
    """Raise if the entry violates the gate (1-199 chars, one sentence)."""
    if not entry or entry.isspace():
        raise ValueError("entry is empty or whitespace-only")
    if len(entry) > 199:
        raise ValueError(f"entry is {len(entry)} chars, over the 199 cap")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal period, at the end.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    self_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
