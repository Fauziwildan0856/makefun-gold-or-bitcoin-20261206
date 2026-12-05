#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it
back and verifies it against the competition gate:

  * valid UTF-8 text
  * 1 to 140 characters
  * not whitespace-only

Standard library only. Deterministic: the same bytes every run.
"""

import os
import sys

ENTRY = (
    "Gold: Bitcoin shed 27% in three days. "
    "A vault that loses a quarter of itself before lunch is a "
    "speculation \u2014 gold's boredom is the point."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if text != ENTRY:
        print("error: read-back does not match the entry", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
