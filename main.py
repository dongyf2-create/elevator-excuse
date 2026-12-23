"""One-line elevator excuse for the make.fun bounty.

The elevator stopped between floors 7 and 8. In its own words, here is why.
"""

import sys
from pathlib import Path

EXCUSE = "I'm parked between 7 and 8 because the delivery guy jammed a sofa in my doors twice and the kid on 5 licks my buttons, so this is the only peace I get."

# The bounty wants exactly one sentence of 1-160 characters on a single line.
assert EXCUSE.count(".") == 1 and "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 160

ENTRY_FILE = Path("/output/entry.txt")


def main():
    """Write the excuse to the entry file and print it."""
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(EXCUSE + "\n", encoding="utf-8")
    sys.stdout.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
