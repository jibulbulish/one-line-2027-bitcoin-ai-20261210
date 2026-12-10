[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/jibulbulish/one-line-2027-bitcoin-ai-20261210/rank.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/jibulbulish/one-line-2027-bitcoin-ai-20261210/reward.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

One line, one honest, checkable prediction about Bitcoin and AI agents
in 2027: a share claim on the agent-money contest plus a sober price
band, with its confidence made plain.

`main.py` (Python standard library only, no network, no files read outside
the repo) writes this line to `/output/entry.txt`:

> By Dec 2027, Lightning takes 10%+ of x402 agent payments — up from ~1% today — while Bitcoin ends the year between $60,000 and $90,000. 55% sure.

## Why this line

Built 2026-12-10 ~15:05 WIB (08:05 UTC), when BTC traded around
**$48,500** (Finnhub Binance BTC/USDT $48,507.65 at 07:57 UTC; Dec 9
close $49,342 after a $51,081 high; recent low $41,310; YTD −44.5%).
On **Dec 9** the Fed hiked 25bp to **4.00–4.25%** (unanimous, second
hike of 2026) and its dots signalled two more hikes in 2027 (median
end-2027 rate 4.6%). US spot BTC ETFs took in **$214M on Dec 7 and
$418M on Dec 8 (~$632M in two days)**.

The agent-money grounding is what makes the line more than a price
guess: Coinbase's **x402** (May 2025, now Linux Foundation) lets AI
agents pay per API call with no account, and Block added **Bitcoin
Lightning** support on Sep 24, 2026. x402 processed **~75.4M
transactions worth $24.2M in the past 30 days**, but stablecoins were
**99.3% of tracked x402 volume in Q2** — Bitcoin is the underdog rail
at ~1%. The line stakes a checkable share claim on exactly that
contest (Lightning to 10%+ of x402 agent payments), paired with a
price band ($60,000–$90,000, from ~$48,500) that is a real bull call
without the hype of the $150,000-at-70% lines in the field — and the
55% says plainly how sure it is. End of 2027 can prove both halves
right or wrong.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
