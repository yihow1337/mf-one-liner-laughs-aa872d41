#!/usr/bin/env python3
"""Write the One-Liner Laughs entry to the competition output directory.

The joke lives in entry.txt next to this file, so there is exactly one copy of
the text and every run emits the same bytes.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def joke():
    """The one-liner: entry.txt with its trailing newline dropped.

    The artifact is a single line, so no newline is emitted; that also keeps
    the entry as few bytes as possible, which is a tie-break in our favour.
    """
    return SOURCE.read_text(encoding="utf-8").rstrip("\n")


def main():
    line = joke()

    # The gate: UTF-8, 1 to 200 characters, not only white space.
    if not 1 <= len(line) <= 200 or not line.strip():
        print("entry.txt fails the gate", file=sys.stderr)
        return 1

    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line, encoding="utf-8", newline="")

    print("%d chars -> %s" % (len(line), target / "entry.txt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
