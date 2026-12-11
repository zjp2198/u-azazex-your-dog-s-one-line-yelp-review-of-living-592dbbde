#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You -- make.fun entry.

Writes one Yelp-style review, in a dog's voice, to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace, a single line.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 Docked one star: my human leaves his slipper "
    "half-eaten by the door, then gasps like I did it. The couch spot is "
    "warm, the belly rubs elite. Would nap here again."
)


def main() -> None:
    # Self-check against the gate: 1-199 chars, not only whitespace, one line.
    assert 1 <= len(REVIEW) <= 199, "review outside 1-199 chars"
    assert REVIEW.strip(), "review is only whitespace"
    assert "\n" not in REVIEW, "review must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
