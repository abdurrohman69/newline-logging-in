#!/usr/bin/env python3
"""The One-Sentence Debugging Rule: name a trap, hand over a move.

Judge order: on subject, trap is real, advice concrete enough to use
the same day, crisp enough to recall mid-debug, time actually saved.
Gate: one sentence of 1..200 characters at /output/entry.txt.
Stdlib only.
"""

import os
import re
import sys

LIMIT = 200
DEST = "/output/entry.txt"

# Upgrade finalists (2026-12-09): sixteen premise-distinct
# challengers dueled the incumbent blind, swap-order, two judges
# each. Three won CLEAR in both orders; those three then dueled
# each other. Stock premises stay banned.
FINALISTS = (
    "When NOT IN returns zero rows though matches plainly exist, "
    "hunt one NULL in the subquery: that single NULL makes SQL "
    "acquit all 10,000 suspects at once.",
    "When a healthy service starts failing every open, count "
    "/proc/<pid>/fd before restarting: at 1,024 descriptors, "
    "even innocence needs a file handle.",
    "When a migration hangs on an empty table, check "
    "pg_stat_activity first: 1 idle-in-transaction session can "
    "hold the lock while doing absolutely nothing.",
    "When a token works in your shell but fails in the service, "
    "print its length, never its value: 33 characters means a "
    "trailing newline is logging in instead of you.",
)

# Blind swap-order duel record: wins, losses. The champion beat
# the incumbent CLEAR/CLEAR and won every finalist duel (4-0);
# the incumbent won no pairing 2-0 against any challenger.
DUELS = {
    0: (6, 0),
    1: (0, 4),
    2: (2, 2),
    3: (0, 2),
}

STOCK = ("rubber duck", "works on my machine", "semicolon",
         "restart it", "clear the cache", "add print")


def rating(index, text):
    """Duel record first, then exact-number and stock checks."""
    wins, losses = DUELS[index]
    points = 10 * wins - 10 * losses
    # An exact number must work inside the verdict, not decorate it:
    # one NULL acquits every suspect, no assumed length needed.
    points += 3 * len(re.findall(r"\b\d+\b", text))
    points -= 25 * sum(word in text.lower() for word in STOCK)
    if len(text) > LIMIT or "\n" in text:
        points -= 1000
    return points


def champion():
    scored = [(rating(i, t), t) for i, t in enumerate(FINALISTS)]
    scored.sort(reverse=True)
    return scored


def check(text):
    # Verdict test: the closing clause must carry the rule. Without
    # it the champion is only a tip, so require the turn to be there.
    if ": " not in text:
        raise ValueError("entry needs its closing verdict clause")
    if not text.strip():
        raise ValueError("empty entry")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    dest = os.environ.get("ENTRY_OUTPUT", DEST)
    ranked = champion()
    entry = check(ranked[0][1])
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(entry)
    with open(dest, encoding="utf-8") as fh:
        if fh.read() != entry:
            raise ValueError("written entry does not match champion")
    for points, text in ranked:
        print(f"[{points:4d}] {len(text):3d} chars  {text}")
    print(f"wrote {len(entry)} chars to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
