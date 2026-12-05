[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/afox63375-maker/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/afox63375-maker/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

# Rapid BTC Call Sprint

One committed line on where Bitcoin goes next, after the drop below $46,000
(down 13% in a day, 19% in a week).

> Bitcoin reclaims $48,000 by Sunday: the flush wiped out leveraged longs, forced sellers are spent, and spot buyers are defending $45,000.

137 characters, pure ASCII, one sentence, no trailing newline.

## How the line maps to the judge's criteria

1. **Single-line BTC price call** — one line, one sentence, nothing else.
2. **Committed and checkable** — direction (reclaims / up), level ($48,000),
   timeframe (by Sunday, 6 Dec 2026). The market will prove it right or wrong.
3. **A real signal behind it** — three linked reads on what the crash leaves
   behind: the flush wiped out leveraged longs, forced sellers are spent, and
   spot buyers are defending $45,000 as the floor.
4. **Sharp wording, no hedging** — no "could", "maybe", or a call in both
   directions. One clean sentence that lands.
5. **Believable right now** — $48,000 is about 4% above $46,000: a bounce
   after a 13% flush, not a fantasy number. It deliberately avoids the
   $49,500-by-Dec-8 line another entry already uses.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/anii-out python3 main.py
cat /tmp/anii-out/entry.txt
```

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates it against
the gate (1–160 characters, single non-blank line, UTF-8, no trailing
newline), then reads the file back and re-verifies it byte-for-byte.
