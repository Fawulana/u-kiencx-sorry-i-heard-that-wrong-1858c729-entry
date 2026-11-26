#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes a single original one-line apology from a smart speaker
that misheard its owner, to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

LINE = "Sorry, I heard 'order a taxi' as 'order a taxi driver' \u2014 he's in your kitchen and keeps asking where to."


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    # Write the line exactly, with no trailing newline: the file
    # must hold one line only, and nothing else.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
