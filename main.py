#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, falsifiable prediction about Bitcoin and AI in
2027 to /output/entry.txt. Standard library only, fully deterministic:
byte-identical output on every run, no clock, no randomness, no network.
"""

import os

ENTRY = (
    "By 1 July 2027, a fully autonomous AI agent will earn its first whole "
    "Bitcoin, paid in full for work no human ever touched."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
