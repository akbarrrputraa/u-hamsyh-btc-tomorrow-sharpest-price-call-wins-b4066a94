"""BTC Tomorrow: Sharpest Price Call Wins - make.fun bounty entry.

Writes a two-sentence BTC call for tomorrow (9 December 2026) to
/output/entry.txt: direction and price path, the single key catalyst,
and an exact invalidation level.

Stdlib only, fully deterministic: the same text on every run. The
grading sandbox has no network, so the anchor snapshot is embedded.

Anchor data (fetched at build time, 2026-12-08 ~21:18 WIB, CoinGecko):
  - BTC/USD $47,558, +1.99% in 24h, 24h range $46,509-$48,213
  - Rebounding from the 5 December capitulation low near $40,800
  - Catalyst: the Fed rate decision on 9 December at 14:00 ET, where a
    25bp hike is almost fully priced in, so the 2027 dots decide.
"""

import os

ANCHOR_PRICE = 47558       # BTC/USD at build time
BREAKOUT = 48800           # above the 7-8 Dec highs near $48,700
TARGET_PRICE = 51200       # short-covering squeeze target
INVALIDATION = 46500       # 4-hour close below kills the call

CALL = (
    "Tomorrow BTC squeezes from $47,600 through $48,800 to $51,200 "
    "when the Fed's fully priced 25bp hike lands with dots showing no "
    "further 2027 tightening, forcing shorts who faded the $40,800 "
    "capitulation low to cover into thin offers. It dies on a 4-hour "
    "close below $46,500 before 14:00 ET."
)


def main():
    # The path must stay ordered: invalidation below the anchor, the
    # breakout above it, and the target above the breakout.
    assert INVALIDATION < ANCHOR_PRICE < BREAKOUT < TARGET_PRICE
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise ValueError("entry must be 1-400 characters, got %d" % len(text))
    if text.count(". ") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
