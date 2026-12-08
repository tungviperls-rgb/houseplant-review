#!/usr/bin/env python3
"""Houseplant's one-line performance review of its human caretaker.

Writes the single review line to $MAKEFUN_OUTPUT_DIR/entry.txt
and prints the same line to stdout. Deterministic: every run
produces byte-identical output.
"""

import os

LINE = (
    "Dear Marcus: you watered me twice in 41 days, then apologized "
    "to my three brown leaves like an apology ever watered anything."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
