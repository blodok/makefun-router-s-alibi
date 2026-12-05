#!/usr/bin/env python3
"""The Router's Alibi — a make.fun program/v1 entry.

Writes one funny line, in the voice of a WiFi router giving its excuse
for dropping the connection at the worst possible moment, to
/output/entry.txt. Pure standard library only.
"""

import os

LINE = (
    "I didn't drop you mid-interview \u2014 "
    "I heard them ask your salary expectations and fainted on your behalf."
)


def validate_entry(line: str) -> str:
    """Guard: the entry line must be non-empty and 1-199 chars long."""
    if not line or not (1 <= len(line) <= 199):
        raise ValueError("entry line must be non-empty and at most 199 chars")
    return line


def main() -> None:
    line = validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
