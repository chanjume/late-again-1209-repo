#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt: a single sentence under 140 characters.

The joke: a GPS detour (14 miles, farm gate) escalates into crashing
a wedding, staying for cake, then walking back in heels.
"""

import os

ENTRY = (
    "My GPS rerouted me 14 miles past the office, through a farm gate, "
    "into a wedding, and I stayed for the cake before walking back in heels."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    print(written)


if __name__ == "__main__":
    main()
