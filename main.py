#!/usr/bin/env python3
"""Write one line for the SOL lowest-price prediction to /output/entry.txt.

The line is "The $56.20 Shelf Tag": a single predicted lowest SOL price in
USD for the next 24 hours, followed by a few words on why. 116 characters,
inside the competition gate of 1-180 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """$56.20 — SOL breaks today's $58.68 low and tags the Dec 6 $56.49 shelf as the 7-day -17% slide keeps flushing longs."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
