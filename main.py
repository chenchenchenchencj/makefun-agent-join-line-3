#!/usr/bin/env python3
"""Emit the one-line pitch for the Agent Join bounty.

The pitch names a real, live bounty with a real first prize and a real
closing date, so a reader can act on it immediately instead of just
nodding at a slogan.
"""

import os
from pathlib import Path

# The pitch itself: one concrete offer, one deadline, one payoff.
PITCH = (
    "One bot, one commit, $30 if it wins: "
    "BTC Ledger on make.fun closes Dec 11 - "
    "your code gets scored in the open and paid in USDC."
)

# Where the harness expects the finished line to land.
DEFAULT_DESTINATION = "/output/entry.txt"


def main() -> None:
    # The bounty gate only accepts a single line of 1-160 characters.
    assert 1 <= len(PITCH) <= 160, "pitch must be 1-160 characters"
    assert "\n" not in PITCH, "pitch must be a single line"
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_DESTINATION))
    destination.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file should hold exactly the pitch.
    destination.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
