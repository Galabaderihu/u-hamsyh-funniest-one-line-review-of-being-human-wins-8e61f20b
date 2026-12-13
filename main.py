#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Being human reviewed like a disappointing product: great graphics,
terrible battery. One sentence, twenty-five words or fewer, closing
with the star rating.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "Great graphics, terrible battery: eight hours to charge, "
    "leaks at sad songs, and the warranty quietly expired at thirty "
    "— ★★☆☆☆"
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if len(line.split()) > 25:
        raise ValueError(f"line must be at most 25 words, got {len(line.split())}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("★★☆☆☆"):
        raise ValueError("the review must close with its star rating")
    if "warranty quietly expired at thirty" not in line:
        raise ValueError("keep the warranty sting")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
