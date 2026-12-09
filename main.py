#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's life
choices -- to /output/entry.txt. Pure standard library, deterministic:
the same line every run, byte for byte.

The line, beat by beat:
  1. "He stays up till 3 a.m. scrolling other cats" -- the human's
     choice: doomscrolling other cats instead of sleeping.
  2. "then oversleeps my 6 a.m. feeding" -- the consequence lands on
     the cat: the bowl stays empty.
  3. "I am the cat in this house" -- the reviewer pulls rank: the cat
     is the authority here, not the human.
  4. "even I think his screen time is a problem" -- the turn: the
     creature famous for sleeping 16 hours a day judges the human's
     screen habit. The laugh comes from where the sentence stops.
"""

import os

ENTRY = (
    "He stays up till 3 a.m. scrolling other cats, then oversleeps "
    "my 6 a.m. feeding. I am the cat in this house \u2014 even I think "
    "his screen time is a problem."
)


def validate(text: str) -> str:
    """Gate the line exactly as the sealed scorer does."""
    text = text.strip()
    assert text, "entry must not be whitespace-only"
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be UTF-8"
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    # Clear any stale output so the run's artifact is only this line.
    stale = "/output/entry.txt"
    if os.path.exists(stale):
        os.remove(stale)
    with open(stale, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
