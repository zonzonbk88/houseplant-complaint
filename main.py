#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner after
a week without water to /output/entry.txt — one line, no trailing newline.
"""

import os

LINE = "EVICTION NOTICE: Water me in 24 hours or I move out. I cannot move."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
