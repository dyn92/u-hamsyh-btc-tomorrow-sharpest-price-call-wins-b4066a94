# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/dyn92/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/dyn92/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small Python program that writes tomorrow's BTC call to
`/output/entry.txt`: one committed direction with a price target, the
single catalyst that can move BTC inside the next 24 hours, and an
exact invalidation level where the call is dead.

## The call

The program derives its levels from a market snapshot taken on the
morning of 2026-12-08 (spot ~$47,850, 24h range $45,781–$48,702):

- **Direction and target:** long, extending to **$51,200**.
- **Catalyst:** a 1-hour close above the $48,700 day high forces the
  shorts piled into the bounce to cover; that liquidation flow is the
  fuel for the extension.
- **Invalidation:** a 1-hour close below **$46,900** kills the call.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=./entry.txt python3 main.py   # local override
```

Pure Python standard library, deterministic: the same bytes on every
run. The program checks its own output against the competition gate
(UTF-8 text, 1–400 characters, not blank) before writing.
