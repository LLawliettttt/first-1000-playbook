#!/usr/bin/env python3
"""Write the "First $1,000 Playbook" entry to /output/entry.txt.

The entry text is a fixed constant, so every run writes the exact same
bytes. Python 3.13 standard library only; no network, no dependencies.
"""

import os

ENTRY = (
    "Sell one-page websites built by your AI agent to local "
    "businesses with no website \u2014 plumbers, dentists, gyms. "
    "The agent researches each business and builds a finished draft "
    "page first, so owners see something real, not an empty pitch. "
    "Charge $250 per page, delivered in 24 hours. "
    "Startup: $0 on free site-builder and agent tiers. "
    "Week-one funnel: contact 100; ~20 reply, 10 view their draft; "
    "close 6 \u00d7 $250 = $1,500 gross. "
    "Each client pays 50% up front by payment link before you build, "
    "so $750 lands in the first days, the rest on delivery before "
    "day 7. "
    "Fees take ~3% ($45), leaving $1,455; one refund still leaves "
    "you above $1,000. "
    "If the pipeline stalls, pivot to the next town, or a different "
    "niche, same way. "
    "Ramp-up: days 1\u20132 win the first two clients, days 3\u20137 "
    "close the rest. "
    "First action today: list 20 businesses with no website and have "
    "your agent build their drafts."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 900


def main() -> None:
    if not (MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH):
        raise ValueError(
            f"entry is {len(ENTRY)} characters, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError(
            "read-back mismatch: /output/entry.txt differs from ENTRY"
        )

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
