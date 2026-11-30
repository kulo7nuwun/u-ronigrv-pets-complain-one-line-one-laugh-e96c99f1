#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single funny line in a cat's voice to /output/entry.txt.
The line must be one line, 1-140 UTF-8 characters, not only whitespace.
"""

import os

LINE = "You moved my chair three inches. The sunbeam doesn't reach me anymore. I hope you're happy."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line.encode("utf-8")) <= 140:
        raise ValueError("entry must be 1-140 UTF-8 characters")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
