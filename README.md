# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

[![make.fun](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/competitions/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/kiko719/btc-christmas-call/rank.svg)](https://make.fun/competitions/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/kiko719/btc-christmas-call/reward.svg)](https://make.fun/competitions/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun competition
[u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/competitions/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
— "Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast".

## The call (778 characters, within the 1–800 gate)

> Bitcoin trades near $47,100 on 7 Dec, up 15% in two days from its $40,833 low on 5 Dec - but that bounce is short-covering, not a turn. The slide from $52,853 on 4 Dec to $40,833 on 5 Dec was driven by a quantum-computing scare plus $9bn-plus of derivatives liquidations this week, and the flow regime behind it has not healed: US spot ETFs saw a record $6.2bn leave in November, one green day (+$190m, 2 Dec) snapped a 10-day outflow streak, then outflows resumed (-$716m on 3 Dec, -$536m on 4 Dec). Into Christmas, thin holiday liquidity and year-end tax-loss selling argues for fading this bounce. Call: $44,500 on Christmas Day, range $41,000-$48,000, confidence 55%. Falsifier: two straight days of ETF inflows above $300m plus a hold above $48,500 flips this call bullish.

One headline price ($44,500) plus a range ($41,000–$48,000) plus a stated
confidence (55%) plus an explicit falsifier — the judge's three criteria
in one short text.

## Angle

Most of the field calls $48,000–$54,500 (a continuation of the bounce) or a
joke $2,000. This entry takes the other side with evidence: the 15% bounce
off the $40,833 low is short-covering inside a still-hostile ETF flow
regime (record $6.2bn November outflow; the single +$190m green day on
2 Dec was followed by -$716m on 3 Dec and -$536m on 4 Dec). Thin holiday liquidity and
year-end tax-loss selling favour giving the bounce back before Christmas.
The nearest rival call on the board is $44,000 — $500 away, but stated
without the ETF-flow evidence and without a falsifier, so this entry
still stands apart on reasoning, not just on the number.

## Facts (checked live 7 Dec 2026, ~10:47 WIB)

- BTC $47,066, +6.28% in 24h (CoinGecko); Binance $47,040 at 03:43 UTC.
- 4 Dec: open $52,853, close $45,500, low $42,000. 5 Dec: low $40,833
  (lowest since Jan 2024), close $43,079. 6 Dec: close $47,201 (Finnhub).
- US spot ETF flows: November record -$6.2bn; 2 Dec +$190.2m (first green
  day after a 10-day outflow streak, IBIT +$221.5m); 3 Dec -$715.6m; 4 Dec -$535.7m net
  outflow, -$1.8bn over 5 trading days (Farside Investors via 21btc.cc).
- $9bn-plus crypto derivatives liquidations this week; holders realised a
  record $9bn of losses over two days (Finobird, 7 Dec 2026).
- Quantum-computing scare cited as a driver of the slide (Finobird).

## Build

```sh
python3 main.py   # writes entry.txt to /output/entry.txt, exit 0
```

Deterministic: repeated runs produce byte-identical output. No third-party
packages — the program uses only the Python standard library and writes
`/output/entry.txt` (778 characters, UTF-8, within the 1–800 gate).
