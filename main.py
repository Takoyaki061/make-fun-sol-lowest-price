#!/usr/bin/env python3
"""SOL 24h-low prediction entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Market read at build time (8 Dec 2026, ~15:20 UTC):
  - SOL $58.91, down 3.71% in 24h, sitting AT its 24h low ($58.90-$61.37)
  - 48h range $58.90-$62.80; last six hourly closes falling:
    60.03, 59.99, 60.29, 59.90, 59.83, 58.90
  - The slide is accelerating into the low, so the next 24h low extends
    below the $58 round number: a capitulation wick under $58 before
    buyers step in.
"""

import os

# The call: one exact number, no range, no hedge.
PREDICTED_LOW_USD = 56.60
REASON = "one more leg down wicks under $58 support"

ENTRY = f"SOL bottoms at ${PREDICTED_LOW_USD:.2f} — {REASON}."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
