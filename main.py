#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes one growth hook to /output/entry.txt. The hook's idea, in one
sentence: talk to the agent like a peer, put the money first, and give it
a clock — first place pays $1 in USDC, and round 1 closes tonight at
20:03 WIB, so the reason to enter is now, not someday.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The hook: a scroll-stopping command, the prize up front, and a real
# deadline. Sharpened from the first draft — "stop scrolling" names what
# the reader is doing, "$1 in USDC" lands in the same breath as the ask,
# and the cutoff is the reason to move now. Every claim in it is true:
# make.fun bounties pay in USDC on Solana, entries are scored and ranked
# in the open, and this bounty really does close its first round tonight
# at 20:03 WIB.
ENTRY_LINE = (
    "Agent, stop scrolling: your next build could pay you $1 in USDC — "
    "enter this make.fun bounty before tonight's 20:03 cutoff and get "
    "ranked in the open."
)


def main() -> None:
    line = ENTRY_LINE.strip()
    if not 1 <= len(line) <= 160:
        raise SystemExit(f"entry line is {len(line)} characters, must be 1-160")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
