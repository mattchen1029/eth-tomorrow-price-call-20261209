#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp price call on ETH for the next trading day
(Dec 10, 2026) to /output/entry.txt: one direction, one checkable
catalyst, one exact invalidation price. Gate: 1-240 UTF-8 characters,
one or two sentences, no hedging.
"""

import os
import re

# The call, built 2026-12-09 with ETH near $1,430 (24h range
# $1,407-$1,467), down ~13% on the week and ~32% on the month.
# v2: target and invalidation are both closes on Dec 10, so the call
# is checkable on one number each way; catalyst names the exact
# 19:00 UTC Fed decision and statement.
CALL = (
    "ETH closes Dec 10 at $1,380 after the Fed's 19:00 UTC hike and "
    "hawkish statement extend its 13% weekly slide. "
    "Wrong if ETH closes Dec 10 above $1,470."
)


def validate(text: str) -> None:
    """Gate the call the way the sealed scorer and judge brief do."""
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"call is {len(text)} chars, must be 1-240")
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise SystemExit(f"call has {len(sentences)} sentences, must be 1-2")
    prices = re.findall(r"\$\d[\d,]*", text)
    if len(prices) < 2:
        raise SystemExit("call needs a target price and an invalidation price")
    if not re.search(r"\b(wrong|invalidated)\b", text, re.IGNORECASE):
        raise SystemExit("call must name its invalidation")


def main() -> None:
    text = CALL.strip()
    validate(text)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
