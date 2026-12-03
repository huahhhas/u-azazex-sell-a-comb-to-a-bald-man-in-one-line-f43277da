#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes one original sales line to $ENTRY_OUTPUT (default /output/entry.txt).
Stdlib only. Deterministic: the same line on every run.
"""
import os

LINE = ("Sir, two dollars for a comb with a lifetime guarantee — "
        "the only hair it will ever touch is your eyebrows.")

# Gate the line the same way the house scorer does: UTF-8 text of 1-199
# characters, not only whitespace, a single line.
assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
assert LINE.strip(), "entry must not be only whitespace"


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
