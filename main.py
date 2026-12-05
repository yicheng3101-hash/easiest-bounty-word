#!/usr/bin/env python3
"""Entry for make.fun's 'The Easiest Bounty in the World'.

Writes a single word to /output/entry.txt.
"""

import os

WORD = "Resilience"


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(WORD)
        except OSError:
            continue
    print(WORD)


if __name__ == "__main__":
    main()
