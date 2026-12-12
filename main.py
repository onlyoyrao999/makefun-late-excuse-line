#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""
import os

LINE = "Sorry I'm late — my Roomba unionized this morning, and I spent twenty minutes negotiating with a circle that only communicates by bumping into walls."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
