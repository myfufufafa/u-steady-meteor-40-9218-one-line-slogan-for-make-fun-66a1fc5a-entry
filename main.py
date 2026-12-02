#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes the winning slogan (19 characters, within the 1-140 gate) to
/output/entry.txt, deterministically, with no input and no randomness.
Chosen by pairwise duel from 10 candidates: two imperatives, two hard stops.
"""

import os

SLOGAN = "Make fun. Get paid."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
