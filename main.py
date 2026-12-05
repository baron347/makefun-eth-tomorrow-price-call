#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single deterministic forecast text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The entry is one fixed string: a price call for ETH tomorrow
(7 December 2026 close), the thesis behind it, and a precise,
checkable invalidation level, per the competition rules.
No network, no randomness, no clock reads, no input files -- the same
bytes come out on every run, so the grader's two executions match.

Entry evidence (researched 6 Dec 2026 ~00:32 WIB / 5 Dec 17:32 UTC,
three independent sources agreeing within 0.1%):
- CoinGecko API: ETH $1,349.05, -13.03% / 24h.
- Coinbase spot API: ETH $1,349.195.
- Kraken ticker: last $1,349.68, 24h open $1,412.77,
  24h high $1,427.31, 24h low $1,240.01.
- CoinPaprika: ETH $1,348.46, -13.31% / 24h, +4.52% / 1h,
  +2.76% / 15m, volume 24h $30.4B (+79.4%), 7d -18.02%, 30d -41.21%.
- Context: 5 Dec 2026 was a liquidation-flush day (-13%): ETH fell
  from ~$1,413 to an intraday low of $1,240, then bounced, already
  +4.5% in the last hour off the low at check time.
- Path to the number: flush low $1,240 held, forced selling climaxed
  on record volume, late shorts piled in during the flush become the
  fuel; thin Sunday liquidity turns their covering into a snap-back.
  Target $1,420 is +5.3% above spot, just above the $1,400 round
  number and just under today's $1,427 high, which caps the move.
  Invalidation: an hourly close below $1,240 -- a fresh low proves
  the flush is not spent.
"""

import os
import sys

ENTRY = (
    "ETH closes 7 December at $1,420. The 5 December flush cut ETH 13% "
    "in a day to $1,240, where forced selling climaxed on $30.4B volume "
    "(+79%) and the low held \u2014 ETH is already +4.5% in the last hour "
    "off it. The late shorts piled in during the flush are now the fuel: "
    "thin Sunday liquidity turns their covering into a snap-back toward "
    "$1,420, just above the $1,400 round number and just under today\u2019s "
    "$1,427 high. Wrong if ETH prints an hourly close below $1,240: a "
    "fresh low means the flush is not spent and the bounce thesis fails."
)

MIN_LEN = 1
MAX_LEN = 600


def check_entry(text: str) -> str | None:
    """Return an error message if the entry breaks a competition rule."""
    if not text.strip():
        return "forecast text is empty"
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        return "forecast text is %d characters, outside the %d-%d limit" % (
            len(text),
            MIN_LEN,
            MAX_LEN,
        )
    # One clear target price and one precise invalidation level.
    if "$1,420" not in text:
        return "forecast text names no $1,420 target price"
    if "$1,240" not in text:
        return "forecast text names no $1,240 invalidation level"
    if "Wrong if" not in text:
        return "forecast text names no invalidation condition"
    # Single clear view: no hedging both ways.
    lowered = text.lower()
    for banned in ("on the other hand", "could go either way", "range of"):
        if banned in lowered:
            return "forecast text hedges both ways: %r" % banned
    return None


def main() -> int:
    problem = check_entry(ENTRY)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
