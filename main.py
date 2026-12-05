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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
