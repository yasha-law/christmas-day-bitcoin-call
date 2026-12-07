#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes a short, date-checked Bitcoin outlook ending in one Christmas Day
2026 price call to /output/entry.txt (or the path given as argv[1] /
ENTRY_OUTPUT, for local checks).

The text is fixed in this file: the entry is a written analysis, not a
live-data program, so the graded run is deterministic and needs no network.
Figures were verified by web research on 7 December 2026 (see BUILD_LOG.md).
The analysis is assembled from four named parts (price, flows, setup, call)
joined in order, so each driver can be read on its own.
"""

import os
import sys

MAX_ENTRY_CHARS = 800

_PRICE = (
    "Bitcoin is ~$47,100 on 7 Dec, up ~7% in a day after crashing to $40,833 "
    "on 5 Dec, but down ~21% in a week and ~38% in a month. US spot ETFs "
)
_FLOWS = (
    "lost $1.38bn in December through 4 Dec (Farside) after a record $6.2bn "
    "November outflow; only 2 Dec (+$190m) was positive. Whales sent ~20,500 "
    "BTC to exchanges in the week to 3 Dec as large wallets shed ~40,000 BTC "
)
_SETUP = (
    "\u2014 the selling behind the 13.7% fall that day. Leverage has flushed: "
    "funding is near zero (Binance -0.0024% per 8h, 7 Dec), so no crowded "
    "long remains. The Fed is ~93% priced to hike 25bp on 9 Dec, a headwind "
    "already priced in. New supply is just 450 BTC a day post-halving: a "
)
_CALL = (
    "floor, not a catalyst. Christmas Day call: $50,000, range "
    "$44,000\u2013$56,000, confidence 55%. Wrong if ETF flows turn positive "
    "three sessions running or the Fed holds."
)

# The entry text is the concatenation of the four parts above, in order.
# Splitting the analysis this way keeps each driver readable on its own
# while the graded output stays one fixed string.
ENTRY = "".join((_PRICE, _FLOWS, _SETUP, _CALL))


def validate_entry(text: str) -> str:
    """Enforce the competition gate: 1-800 characters, not only whitespace."""
    text = text.strip()
    if not (1 <= len(text) <= MAX_ENTRY_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be 1-{MAX_ENTRY_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    return text


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt"
    )
    text = validate_entry(ENTRY)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
