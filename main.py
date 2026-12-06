#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin, gold or AI in 2027
to /output/entry.txt (fallback: ./entry.txt next to this file).
Standard library only, fully deterministic.
"""

import os
import sys

# Candidate lines, each one sentence of at most 200 characters.
# Scored in the checkpoint on boldness, wit, punch and how specific
# and checkable the call is; FINAL is the winner.
CANDIDATES = [
    "In 2027 Bitcoin will top $250,000, then crash below $40,000 before Christmas, and the same influencers will call both moves obvious.",
    "By late 2027 an AI agent will hold a real job, get fired for missing a deadline, and sue its employer for wrongful termination.",
    "In 2027 gold will break $5,000 an ounce because central banks will trust a rock more than each other's promises.",
    "In 2027 Satoshi's coins will move for the first time, Bitcoin will shed a third in a day, and everyone will call it a healthy correction.",
    "In 2027 the most trusted news anchor in America will be an AI, and viewers will know it and prefer it anyway.",
    "In 2027 a chatbot will win a mayoral election on a promise to answer every email within a minute.",
    "In 2027 one Bitcoin will buy less gold than it did in 2021, and maximalists will call the chart fake.",
    "By the end of 2027, the best-selling novel of the year will be written by an AI that never read a book.",
]

FINAL = CANDIDATES[3]


def check(text):
    """Return a list of gate violations for a candidate line."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if "\n" in text or "\r" in text:
        problems.append("not one line")
    if not 1 <= len(text) <= 200:
        problems.append("length %d outside 1-200" % len(text))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    for line in CANDIDATES:
        problems = check(line)
        if problems:
            print("candidate rejected: %s -> %s" % (line, problems), file=sys.stderr)
            return 1
    problems = check(FINAL)
    if problems:
        print("FINAL rejected: %s" % problems, file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FINAL)

    print("wrote %d chars to %s" % (len(FINAL), out_path))
    print(FINAL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
