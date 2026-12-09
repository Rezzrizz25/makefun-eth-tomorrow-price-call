#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single 1-2 sentence ETH call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).

The call is deterministic and self-contained: no network access, no
external input, standard library only. It was grounded at build time in
the live ETH price of $1,430.03 USD (CoinGecko, 9 Dec 2026): long from
~$1,430, targeting a break above $1,500 on net spot ETF inflows, dead
if ETH trades below $1,400.
"""

import os

CALL = (
    "Long ETH tomorrow: net spot ETF inflows carry it through $1,500. "
    "Dead if ETH trades below $1,400."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
