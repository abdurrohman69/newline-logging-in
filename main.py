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

# Five finalists from an eighteen-draft pool. Stock premises (print
# statements, rubber duck, works-on-my-machine, semicolon, restart)
# were banned first; the field titles were already full of generic
# reproduce-first / read-the-error / bisect rules.
FINALISTS = (
    "When a token works in your shell but fails in the service, "
    "print its length, never its value: 33 characters means a "
    "trailing newline is logging in instead of you.",
    "When users see each other's data, read the cache key before "
    "the query: a key with no tenant ID is a data leak with an "
    "excellent hit rate.",
    "When every request times out at once, count open connections "
    "before reading queries: a pool of 10 makes the 11th request "
    "look like the database is on fire.",
    "Write what you expect before you run the test: a result you "
    "never predicted cannot teach you anything, it can only agree "
    "with you.",
    "Log the message ID before processing it, never after: a "
    "crashing worker deletes exactly the evidence you needed, "
    "then restarts innocent.",
)

# Blind swap-order duel record: wins, losses. The champion beat the
# cache-key, pool, and predict-first finalists and a short conceptual
# winner archetype, each 2-0 in both orders (8-0 total).
DUELS = {
    0: (8, 0),
    1: (0, 2),
    2: (2, 2),   # beat message-ID 2-0, lost to champion 0-2
    3: (2, 2),   # beat archetype 2-0, lost to champion 0-2
    4: (0, 2),
}

STOCK = ("rubber duck", "works on my machine", "semicolon",
         "restart it", "clear the cache", "add print")


def rating(index, text):
    """Duel record first, then exact-number and stock checks."""
    wins, losses = DUELS[index]
    points = 10 * wins - 10 * losses
    # An exact number must work inside the verdict, not decorate it:
    # 33 is the tell that a 32-char token picked up a newline.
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
