#!/usr/bin/env python3
"""One Word Monday — make.fun bounty entry.

Writes exactly one word to /output/entry.txt.

The word: Relapse.

Two days off, clean and free — then Monday, and you're back on it.
It lands the Monday feeling at once (the weekend's freedom wearing off,
the grind pulling you back in), it is fresh rather than the first obvious
word anyone reaches for, and it carries a wry, self-deprecating warmth.
It needs no explanation and nothing around it.
Monday is the relapse itself: the week begins by pulling you back to the very habit you swore off on Sunday night.

Deterministic: no input, no randomness, no network, no clock. The same
bytes come out on every run.
"""

import os

WORD = "Relapse"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
