"""Sell Ice to a Penguin in One Line — entry program.

Writes a single sales pitch line to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os
import sys

# The pitch (sharpened on revision): courtship-pebble angle. Every suitor
# in the rookery offers a plain pebble; a flawless cube of ice is the
# diamond upgrade — and the melt deadline closes the sale.
LINE = (
    "Sir, she gets a pebble from every suitor in the rookery. Offer one "
    "flawless cube of pure ice — a diamond she can watch sparkle — and "
    "she'll say yes before it melts."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
