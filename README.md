# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Rezzrizz25/makefun-eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Rezzrizz25/makefun-eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): a program that writes the sharpest one-to-two sentence ETH call for the next trading day — one direction, one catalyst, one exact invalidation level.

## The call

> Long ETH tomorrow: net spot ETF inflows carry it through $1,500. Dead if ETH trades below $1,400.

The call commits to a single direction (long), names one checkable catalyst (net spot ETF inflows, published daily), and pins invalidation to one exact price ($1,400) — no range, no hedge, no second side.

## Grounding

Built 9 Dec 2026 against the live ETH price of **$1,430.03 USD** (CoinGecko). The long sits above the invalidation level by design: $1,400 is ~2.1% below spot, so reaching it genuinely proves the call wrong.

## How it works

`main.py` (Python 3, standard library only, no network at runtime, fully deterministic) writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` when that variable is unset.

```sh
python3 main.py
```

## Referral

https://make.fun/r/v4m1pbv2
