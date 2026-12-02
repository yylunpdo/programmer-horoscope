#!/usr/bin/env python3
"""Funniest one-line programmer horoscope: writes one single-line
horoscope to /output/entry.txt. Pure standard library, no dependencies.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 159
characters, not only white space. The horoscope must read like a real
star-sign forecast until the last few words, land a joke about
programming work, and stay fresh: no stock lines about it working on
my machine, 404, coffee, or turning it off and on again. Second
person throughout, one line, no setup followed by an explainer.
The punchline lands in the final clause, after the forecast setup.
"""

import os

# One line, 140 characters: forecast setup, then the sprint-board joke.
ENTRY = (
    "Venus enters your sprint board today: the ticket you estimated at "
    "two points will take three standups, one rollback, and your whole "
    "weekend."
)


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, (
        f"entry is {len(text)} chars, gate needs 1-159"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
