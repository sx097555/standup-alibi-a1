#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes a single sentence — the funniest excuse for missing the morning
standup — to /output/entry.txt, and prints it to stdout.
"""

import os
import sys

EXCUSE = (
    "Sorry I missed standup — I woke up at 7:58, tripped over the dog, "
    "and spent the next forty minutes outside my own front door while "
    "my smart lock demanded a code I set in 2019 and immediately "
    "forgot, so by the time it believed I live here, standup was over."
)


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= 600:
        print(f"excuse is {len(text)} chars, must be 1-600", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
