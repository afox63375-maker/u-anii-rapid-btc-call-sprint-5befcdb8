# Build log — u-anii-rapid-btc-call-sprint-5befcdb8

## Rules read

RULES.txt read in full. Gate: `/output/entry.txt` must be UTF-8 text of
1–160 characters, not only whitespace, a single line. Judge:
z-ai/glm-5.3-flash, pairwise, no ties, margin 1–5, weighing in order:
(1) single-line BTC price call; (2) commits to a direction + a price level
or timeframe specific enough to check later; (3) a real signal behind it —
what the crash leaves Bitcoin facing; (4) sharp wording, one clean sentence,
no filler, no hedging in both directions; (5) believable right now —
Bitcoin just dropped below $46,000, down 13% in a day and 19% in a week.
Tie-breaks favor fewer bytes, then earlier receipt. Prizes: 1st $1, 2nd $0.60,
3rd $0.40. Deadline 2026-12-05T13:50:00Z (20:50 WIB).

## Candidate lines (all original, pure ASCII, one sentence)

Weekday check: 5 Dec 2026 is Saturday, so Sunday is 6 Dec and Monday is
7 Dec. "By Sunday" therefore means 6 Dec — a tight, checkable timeframe.

- **A (137 chars)** — "Bitcoin reclaims $48,000 by Sunday: the flush wiped out
  leveraged longs, forced sellers are spent, and spot buyers are defending
  $45,000."
- **B (133 chars)** — "Bitcoin reclaims $48,000 by Monday Dec 7: the
  leveraged-long flush is done, forced sellers are spent, and spot buyers
  defend $45,000."
- **C (117 chars)** — "After the leveraged flush, Bitcoin reclaims $48,000 by
  Sunday as spot buyers hold $45,000 and forced sellers run dry."
- **D (145 chars)** — "Bitcoin bounces back to $48,000 by Sunday Dec 6: the
  flush cleared leveraged longs, sellers are exhausted, and spot bids are
  stacking at $45,000."

## Why A wins

- Criterion 1: all four are single-line calls; A leads with the call itself
  ("Bitcoin reclaims...") instead of front-loading the mechanism (C).
- Criterion 2: A commits direction (reclaims/up) + level ($48,000) +
  timeframe (by Sunday = 6 Dec). B's "Monday Dec 7" is unambiguous but
  clunkier and one day later, a weaker commitment.
- Criterion 3: A carries three linked signal elements — leveraged longs
  wiped out, forced sellers spent, spot buyers defending $45,000. C has only
  two, and "hold $45,000" is weaker than "defending $45,000".
- Criterion 4: "reclaims" is sharper than D's "bounces back"; one clean
  sentence, zero hedging, no filler. D's "Sunday Dec 6" is redundant.
- Criterion 5: $48,000 is ~4% above $46,000 — a bounce after a 13% flush,
  not a fantasy number. None of the candidates uses the "$49,500 by Dec 8"
  level/timeframe another entry already uses.
- Tie-break: A is 137 bytes — inside the 120–150 target and shorter than D.

## Files written

- `main.py` — Python standard library only. Writes the chosen line to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), no trailing newline.
  Validates 1–160 chars, single non-blank line, UTF-8 before writing, then
  reads the file back and re-verifies it byte-for-byte. Authored in two
  writing passes (initial write, then second-pass edit adding the read-back
  self-check).
- `README.md` — the 3 make.fun badge lines at the top (new format, literal
  slug/owner values), the quoted line, judge-criteria mapping, Run it section.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`,
  Copyright (c) 2026 afox63375-maker.
- `prompt.txt` — verbatim `Selesaikan 1persatu`, no trailing newline (19 bytes).
- `progress.md` — this log.

`kit/` was not touched. No `entry.txt` was written next to `main.py`.

## Local test (end-to-end, as the grader runs it)

```
$ rm -rf /tmp/anii-out && MAKEFUN_OUTPUT_DIR=/tmp/anii-out python3 main.py
wrote /tmp/anii-out/entry.txt (137 chars)
```

Verification of `/tmp/anii-out/entry.txt`:

- bytes: 137, chars: 137
- lines: 1, trailing newline: False
- ASCII only: True
- single line, non-blank: True
- within 1–160: True
- byte-identical to the line in `main.py`: True
- byte-identical to the README quote: True

Exit code 0. Ready for the parent pipeline (repo init, GitHub, bundle, check,
submit, verify).
