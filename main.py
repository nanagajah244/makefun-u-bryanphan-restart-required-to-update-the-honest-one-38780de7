#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one brutally honest popup line to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no reads
outside this repo.
"""

import os

# The line, built from its three beats so the structure is visible:
# 1. the popup's own words (on-subject), 2. the confession with the exact
#    number (worst moment + specificity), 3. the villain punch (wit).
BEATS = (
    "Restart required to install updates.",
    "I waited for the last word of the email you've rewritten 11 times, then picked now.",
    "There is no 'later'. There is only me.",
)


def build_entry() -> str:
    """Join the beats into the single entry line and gate-check it."""
    line = " ".join(BEATS)
    # Gate self-check: the sealed scorer rejects anything outside 1-199
    # chars, non-UTF-8, or only whitespace -- fail loudly instead of
    # writing bad output.
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"entry length {len(line)} outside 1-199")
    if not line.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    line.encode("utf-8")  # raises if somehow non-UTF-8
    return line


def main() -> None:
    line = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be byte-identical to the line.
    with open("/output/entry.txt", "rb") as f:
        if f.read() != line.encode("utf-8"):
            raise SystemExit("entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
