#!/usr/bin/env python3
"""Fortune in One Breath -- a make.fun program/v1 entry.

Writes one fortune-cookie line for a person living in 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line was drafted over several revisions against the judge's brief:
a real single-sentence fortune, wise a week later, memorable, speaking
to a life of screens, speed and uncertainty, and generous counsel
rather than a scolding or a slogan.

Revision history of the line:
  v1 "Put your phone down and your life will quietly come back to meet
      you." -- too scolding ("put your phone down"), and a cliche.
  v2 "The algorithm knows what keeps you scrolling; only you know what
      keeps you." -- a clever turn, but it leans on wordplay, and
      "algorithm" dates fast.
  v3 "Speed will sell you the whole world; stillness will show you
      your own." -- strong parallel, but it speaks to speed only,
      not to screens.
  v4 "The screen will always offer more; your life is asking for
      enough." -- the keeper: the endless feed ("always offer more")
      set against the old wisdom of enough; an invitation, not a
      scolding. It names the screen, it will still read true years
      from now, and "more" against "enough" is the turn that stays
      after one reading.
"""

import os
import sys

# Drafted candidates, in revision order; the winner is picked by fixed index.
CANDIDATES = [
    "Put your phone down and your life will quietly come back to meet you.",
    "The algorithm knows what keeps you scrolling; only you know what keeps you.",
    "Speed will sell you the whole world; stillness will show you your own.",
    "The screen will always offer more; your life is asking for enough.",
]
WINNER_INDEX = 3


def validate(line: str) -> None:
    """Enforce the published gate: UTF-8 text, 1-80 chars, not blank,
    a single sentence on one line."""
    if not line or not line.strip():
        raise ValueError("fortune is empty or only white space")
    if len(line) > 80:
        raise ValueError(f"fortune is {len(line)} chars, over the 80-char gate")
    if "\n" in line or "\r" in line:
        raise ValueError("fortune must be a single line")
    # A single sentence: exactly one sentence-ending mark, at the end.
    endings = sum(line.count(c) for c in ".!?")
    if endings != 1 or not line.endswith((".", "!", "?")):
        raise ValueError("fortune must be exactly one sentence")


def main() -> int:
    fortune = CANDIDATES[WINNER_INDEX]
    validate(fortune)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the fortune, so the
    # gate counts the line itself (66 chars). Nothing is written
    # anywhere else -- never inside this repository.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(fortune)
    # Read back and confirm the file holds exactly the fortune.
    with open(path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    if written != fortune:
        raise ValueError("read-back mismatch: entry.txt does not hold the fortune")
    if len(raw) > 80:
        raise ValueError(f"entry.txt is {len(raw)} bytes, over the 80-char gate")
    print(f"Wrote {len(fortune)} chars to {path}: {fortune}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
