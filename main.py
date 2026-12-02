#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single text message a houseplant sends its owner after a week
without water to /output/entry.txt.

The line was chosen by a round-robin pairwise tournament of 10 candidate
lines, judged with the kit's own judge brief (Caffeine router as the
judge). Winner: 8 wins out of 9 games, highest total margin (25).
Runner-up: "I counted seven days by the cracks in my soil. You counted
none." (8 wins, margin 22). Full results in tournament.jsonl.

Deterministic: Python stdlib only, no network, no runtime key, fixed text.
"""

import os

LINE = "You watered the succulent. The succulent. I have receipts."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
