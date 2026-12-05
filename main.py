#!/usr/bin/env python3
"""Write one word to the entry file.

This is the entry for make.fun's 'The Easiest Bounty in the World'.
The program is deterministic: it always writes the same single word,
with no network access and no randomness, and prints that word.
"""

import os
import sys

WORD = "Resilience"

# Candidate output locations, in preference order. The absolute path
# is the one the bounty grades; the relative path is a local fallback
# for machines where the root directory is not writable.
OUTPUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def ensure_parent(path: str) -> None:
    """Create the parent directory of path, ignoring an empty parent."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def write_word(path: str) -> bool:
    """Write WORD to path. Return True when the write succeeded."""
    try:
        ensure_parent(path)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(WORD)
        return True
    except OSError:
        return False


def read_back(path: str) -> str:
    """Read path back as text, returning an empty string on failure."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return ""


def main() -> int:
    """Try each output path in turn until one write verifies."""
    if not WORD:
        print("entry word is empty", file=sys.stderr)
        return 1
    for path in OUTPUT_PATHS:
        if write_word(path) and read_back(path) == WORD:
            print(WORD)
            return 0
    print("could not write entry", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
