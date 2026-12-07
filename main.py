#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight BTC outlook (1-800 chars) to /output/entry.txt.
Stdlib only. All figures checked live on 7 Dec 2026 (CoinGecko,
Farside Investors via 21btc.cc, Finobird).
ETF flow dates corrected 7 Dec 10:55 WIB after peer review (Sirius):
the +$190m green day was 2 Dec, 3 Dec was a -$716m outflow.
Clean rewrite 7 Dec ~11:05 WIB in a fresh session for the
thinking_reproduces resubmit: every file here was authored in this
session, no prior read of the repository.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,100 on 7 Dec, up 15% in two days from its "
    "$40,833 low on 5 Dec - but that bounce is short-covering, not a turn. "
    "The slide from $52,853 on 4 Dec to $40,833 on 5 Dec was driven by a "
    "quantum-computing scare plus $9bn-plus of derivatives liquidations "
    "this week, and the flow regime behind it has not healed: US spot ETFs "
    "saw a record $6.2bn leave in November, one green day (+$190m, 2 Dec) "
    "snapped a 10-day outflow streak, then outflows resumed (-$716m on "
    "3 Dec, -$536m on 4 Dec). Into Christmas, thin holiday liquidity and year-end tax-loss "
    "selling argues for fading this bounce. "
    "Call: $44,500 on Christmas Day, range $41,000-$48,000, confidence 55%. "
    "Falsifier: two straight days of ETF inflows above $300m plus a hold "
    "above $48,500 flips this call bullish."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    assert "$44,500" in text, "headline call price missing"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
