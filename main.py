"""Christmas Day Bitcoin Call — the entry program.

A tight Bitcoin outlook in English with one Christmas Day (Dec 25, 2026)
price call: $49,662, range $45,000-$51,500, confidence 55%. The call rests
on live data fetched 2026-12-07 ~04:00 UTC (12:00 CST), verified across
three sources (CoinGecko $47,165, Coinbase $47,162, Kraken $47,132):
BTC ~$47,165, 24h change +6.90%, 24h volume $45.6B, 24h range
$45,846-$47,500, rebounding from the $41,334 low after the $51,929 slide.
The slide is $10,594.61; its 78.6% retracement is $49,662, the next level
above the 61.8% level ($47,882) price is testing now.

Deterministic: the same outlook on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

FORECAST = (
    "Bitcoin $49,662 on Christmas Day (Dec 25, 2026). BTC trades $47,165, "
    "up 6.9% in 24h on $45.6B volume, rebounding from the $41,334 low after "
    "the $51,929 slide \u2014 a 55% retracement of that $10,595 drop, now "
    "testing the 61.8% level at $47,882, with the 24h high $47,500 just "
    "under it. Three drivers into year-end: thin "
    "holiday liquidity amplifies moves both ways; ETF flows decide whether "
    "the bounce holds above $46,632; and the Fed path into 2027 sets the "
    "risk backdrop. With 18 days of runway and momentum, the 78.6% "
    "retracement at $49,662 is the next level, with the old high $51,929 "
    "capping the move. Range $45,000\u2013$51,500. Confidence 55%."
)


def write_entry() -> Path:
    """Write the outlook to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-1200 chars."""
    text = FORECAST.strip()
    if not 1 <= len(text) <= 1200:
        raise ValueError(f"outlook is {len(text)} chars, must be 1-1200")
    if not text.strip():
        raise ValueError("outlook must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read the file back: a partial write or encoding slip must fail loudly
    # here instead of shipping a corrupt entry to the grader.
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(text)} chars)", flush=True)
    return target


if __name__ == "__main__":
    write_entry()
