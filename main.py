#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — round-2 entry program.

Writes one original sales line to $ENTRY_OUTPUT (default /output/entry.txt).
Stdlib only. Deterministic: the same line on every run.
"""
import os

LINE = ("Sir, two dollars — this comb doubles as a back-scratcher, "
        "and unlike your hair, it will never leave you.")

# Gate the line the same way the house scorer does: UTF-8 text of 1-199
# characters, not only whitespace, a single line. The 199-character cap is
# the house one-liner limit; keeping it a named constant makes the gate
# self-documenting and lets main() re-check it before writing.
MAX_LINE_LENGTH = 199

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= MAX_LINE_LENGTH, "entry must be 1-199 characters"
assert LINE.strip(), "entry must not be only whitespace"


def main():
    """Write the entry line to $ENTRY_OUTPUT.

    Re-validates the line length here (not just at import) so a stale or
    edited LINE can never reach the output file unchecked.
    """
    assert 1 <= len(LINE) <= MAX_LINE_LENGTH, "entry must be 1-199 characters"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
