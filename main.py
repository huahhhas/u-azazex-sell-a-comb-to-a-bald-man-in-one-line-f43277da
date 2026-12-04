"""One line to sell a comb to a bald man.

The pitch is simple: don't sell the comb as a comb. Sell it as the
back-scratcher that sticks around, unlike the hair that left.
"""

import os
from pathlib import Path

# The entry line. Round-2 entry for the "Sell a Comb to a Bald Man in
# One Line" bounty. 104 characters, well inside the house gate.
LINE = (
    "Sir, two dollars \u2014 this comb doubles as a back-scratcher, "
    "and unlike your hair, it will never leave you."
)

MAX_LINE_LENGTH = 199

# Catch a bad line at import time, before anything is written.
assert "\n" not in LINE, "entry must be a single line"
assert "\r" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= MAX_LINE_LENGTH, "entry length outside 1-199"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    """Write the pitch to $ENTRY_OUTPUT (default /output/entry.txt)."""
    if not 1 <= len(LINE) <= MAX_LINE_LENGTH:
        raise ValueError("entry length outside 1-199 characters")
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-blank line")

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
