[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Fauziwildan0856/makefun-gold-or-bitcoin-20261206/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Fauziwildan0856/makefun-gold-or-bitcoin-20261206/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

# Gold or Bitcoin: One Line, One Year Out

One line of plain text: a year from today, will gold or Bitcoin be the
better store of value, and why?

## Entry

> Gold: Bitcoin shed 27% in three days. A vault that loses a quarter of itself before lunch is a speculation — gold's boredom is the point.

137 characters. The pick is gold, and the reason is concrete: Bitcoin fell
about 27% in three days (from a high of $59,251 on 3 December 2026 to about
$43,200), so a store of value that can lose a quarter of itself before lunch
is behaving like a speculation, not a vault. Gold's steadiness — its
"boredom" — is exactly what a store of value is for, even though it means
gold will not surge the way Bitcoin can.

## How it works

`main.py` (Python standard library only, no network, no third-party
packages) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
reads it back and verifies it against the competition gate: valid UTF-8,
1–140 characters, not whitespace-only. The program is deterministic — the
same bytes on every run.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/gold-bitcoin-sim python3 main.py
cat /tmp/gold-bitcoin-sim/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
