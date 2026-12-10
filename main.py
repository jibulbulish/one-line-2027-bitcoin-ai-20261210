#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line to /output/entry.txt: an honest, checkable prediction
about Bitcoin and AI agents in 2027.

Built 2026-12-10 ~15:05 WIB (08:05 UTC), when BTC traded around
$48,500 (Finnhub Binance BTC/USDT $48,507.65 at 07:57 UTC; Dec 9 daily
close $49,342, Dec 9 high $51,081 just before the Fed decision; recent
low $41,310; YTD -44.5%, 1-month -33%). Context: on Dec 9 the Fed
hiked 25bp to 4.00-4.25% (unanimous 12-0, second hike of 2026) and its
dot plot signalled two more hikes in 2027 (median end-2027 rate 4.6%);
BTC spiked to ~$51,081, slid below $50,000 within minutes of the
decision, then traded ~$48,500-49,500 on Dec 10. US spot BTC ETFs took
in $214M on Dec 7 and $418M on Dec 8 (~$632M in two days). US November
CPI is due today, Dec 10, at 13:30 UTC.

The agent-money grounding: Coinbase's x402 (May 2025, now Linux
Foundation) lets AI agents pay per API call with no account; Block
added Bitcoin Lightning support on Sep 24, 2026. x402 processed
~75.4M transactions worth $24.2M in the past 30 days, but stablecoins
were 99.3% of tracked x402 volume in Q2 (Circle) -- Bitcoin is the
underdog rail at ~1%. Lightning Labs open-sourced its L402 agent kit
in Feb 2026; Mastercard Agent Pay and Visa Intelligent Commerce
launched Apr 2025; Google AP2 arrived Sep 2025. The line stakes a
share claim on that contest (Lightning 10%+ of x402 agent payments,
up from ~1%) plus a sober price band ($60,000-$90,000, from ~$48,500)
with an explicit 55% confidence -- specific enough for end-2027 to
prove right or wrong, hedged rather than hyped.

Python standard library only. No network, no files read outside the
repo. The line is a fixed constant: the program is deterministic.
"""

import os

LINE = (
    "By Dec 2027, Lightning takes 10%+ of x402 agent payments "
    "\u2014 up from ~1% today \u2014 while Bitcoin ends the year "
    "between $60,000 and $90,000. 55% sure."
)


MAX_CHARS = 200  # competition gate: one line, 1-200 characters


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert text.strip(), "line must not be blank"
    assert "\n" not in text, "line must be a single line"


def main() -> None:
    validate(LINE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip guard: the bytes on disk must decode back to the line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "round-trip mismatch in entry.txt"


if __name__ == "__main__":
    main()
