"""A pillow with a past, a new pillowcase, and one very badly timed owner.

Writes the pillow's complaint to entry.txt after checking that the lie, the
arrival and the drool still happen in that order.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
COMPLAINT = (
    "I had just told the new pillowcase my stains were coffee "
    "when you climbed into bed and drooled right in front of her."
)
# Every word belongs to a beat, so a word lost between two beats is noticed too.
BEATS = (
    "I had just told the new pillowcase",
    " my stains were coffee",
    " when you climbed into bed",
    " and drooled right",
    " in front of her.",
)


def problems(line):
    found = []
    words = line.split()
    if any(one == two for one, two in zip(words, words[1:])):
        found.append("the pillow stutters")
    if not 1 <= len(line) <= LIMIT:
        found.append(f"{len(line)} characters, allowed 1 to {LIMIT}")
    if not line.isascii() or not line.isprintable():
        found.append("only plain characters on a single line")
    if line != " ".join(line.split()):
        found.append("stray spaces")
    if [c for c in line if c in ".?!"] != ["."] or line[-1:] != ".":
        found.append("one sentence, one full stop, at the end")
    if not line.startswith("I "):
        found.append("the pillow has to speak first")
    spots = [line.find(beat) for beat in BEATS]
    if -1 in spots or spots != sorted(spots):
        found.append("the lie, the arrival and the drool are missing or out of order")
    if any(line.count(beat) > 1 for beat in BEATS):
        found.append("told twice")
    if not line.endswith(BEATS[-1]):
        found.append("she has to be the last to see it")
    return found


def main():
    found = problems(COMPLAINT)
    if found:
        sys.exit("\n".join(found))
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(COMPLAINT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
