#!/usr/bin/env python3
"""One-line sales pitch: an absurd product for the buyer who needs it least.

A mirror for a vampire — the one customer who has never seen their own
reflection. Dead straight until the last few words.
"""

import os

LINE = "Vampires: buy one mirror, see yourself for the first time in 300 years \u2014 $19.99, soul sold separately."


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
