#!/usr/bin/env python3
"""One-line programmer horoscope for make.fun.

The program does one small thing: it writes a single horoscope line
to /output/entry.txt. The gate wants 1-159 UTF-8 characters, one line,
nothing blank-only. The joke is a forecast with a sting in the tail:
Venus moves into the sprint board and the estimate falls apart.
"""

import os

HOROSCOPE = "Venus enters your sprint board today: the ticket you estimated at two points will take three standups, one rollback, and your whole weekend."
OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def gate_ok(line):
    """True when the line fits the 1-159 character, single-line gate."""
    return bool(line.strip()) and "\n" not in line and len(line) <= 159


def main():
    line = HOROSCOPE.strip()
    if not gate_ok(line):
        raise SystemExit(f"horoscope fails the gate: {len(line)} chars")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {OUTPUT_DIR}/{OUTPUT_FILE} ({len(line)} chars)")


if __name__ == "__main__":
    main()
