[![make.fun competition](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) [![make.fun rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/KIM7667/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) [![make.fun reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/KIM7667/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

## The call

> Bitcoin closes tomorrow above $50,000, extending the rebound from Saturday's $40,875 low after the joint Anthropic-OpenAI statement restored risk appetite. A daily close below $45,800 invalidates the call.

## Why this call

Bitcoin was trading near $47,700 on Dec 8 (~01:00 UTC), up from a Dec 7 close near $47,540, having already rebounded sharply off Saturday's $40,875 low. The rebound was sparked by a joint Anthropic–OpenAI statement on Sunday that lifted risk appetite roughly 7% — a single, specific, still-fresh catalyst rather than vague momentum. $50,000 is the obvious next magnet: a round number and the bullish trigger above the current range. The invalidation is equally specific: a daily close below $45,800 would break the rebound structure and put the $45,000 support zone back in play.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` is pure Python 3.13 standard library (`os` only), deterministic — no clock, no randomness, no network — and writes exactly two sentences to `/output/entry.txt`, asserting the 1–400 character range, no trailing whitespace, and a read-back match.

## License

MIT — see [LICENSE](LICENSE).
