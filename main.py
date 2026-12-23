"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

The elevator parks itself between the 7th and 8th floors and explains why:
a delivery guy jammed a sofa in its doors twice, and the kid on 5 keeps
licking its buttons — so this is the only peace it gets.
"""

import os
import sys

# The elevator's excuse, one line.
EXCUSE_LINE = (
    "I'm parked between 7 and 8 because the delivery guy jammed a sofa in "
    "my doors twice and the kid on 5 licks my buttons, so this is the only "
    "peace I get."
)

# The excuse must be exactly one sentence on one line.
assert EXCUSE_LINE.count(".") == 1 and "\n" not in EXCUSE_LINE
# The competition gate allows 1 to 160 characters.
assert 1 <= len(EXCUSE_LINE) <= 160

OUT_PATH = os.path.join("/output", "entry.txt")


def write_entry():
    """Save the excuse line to the entry file, then print it."""
    folder = os.path.dirname(OUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE_LINE + "\n")
    # Read it back: the saved file must match the printed line exactly.
    with open(OUT_PATH, encoding="utf-8") as handle:
        assert handle.read() == EXCUSE_LINE + "\n"
    sys.stdout.write(EXCUSE_LINE + "\n")


if __name__ == "__main__":
    write_entry()
