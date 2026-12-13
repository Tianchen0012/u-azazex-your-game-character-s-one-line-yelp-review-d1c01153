#!/usr/bin/env python3
"""Write a one-star Yelp review from a game character to /output/entry.txt.

The reviewer is the platformer hero; the reviewed business is the player
who keeps respawning into the same spike pit.
"""

import os

LINE = (
    "★☆☆☆☆ He's died to the same spike pit 47 times, respawns and sprints "
    "straight back in like it's a loyalty program — somehow I'm the one "
    "with three hearts and no health insurance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
