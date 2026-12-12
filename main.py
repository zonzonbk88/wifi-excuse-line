#!/usr/bin/env python3
"""Write one funny line: the Wi-Fi router's excuse for dropping.

The line was chosen with a pairwise-tournament writing process
(see wifi-excuse-line-candidates.md). This program writes it to
/output/entry.txt, falling back to entry.txt beside this file if
/output is not writable.
"""

import os

ENTRY = (
    "Sorry I dropped you — you exiled me behind a bookshelf in 2019, "
    "and my signal's been whispering through Tolstoy ever since."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
