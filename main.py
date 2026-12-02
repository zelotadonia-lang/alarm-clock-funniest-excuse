#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse entry.

Writes one deadpan excuse from an alarm clock to /output/entry.txt.
The line won a blind 14-candidate tournament: three escalating beats
(the dog ate the snooze button, then the clock, then the clock reports
from inside the dog), straight-faced, no explanation of the joke.
Deterministic: the same line, byte for byte, on every run, every morning.
"""

import os

LINE = "I rang at 6. Your dog ate my snooze button, then me. I am inside the dog now."


def main() -> None:
    # The gate allows 1-100 characters; refuse to write an out-of-range line
    # rather than submit an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 100, "entry line must be 1-100 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
