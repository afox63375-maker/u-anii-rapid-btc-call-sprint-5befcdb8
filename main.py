#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed BTC price call to entry.txt.

Standard library only. The line is a single sentence: direction, a price
level, a timeframe, and the signal behind the call.
"""

import os
import sys

LINE = (
    "Bitcoin reclaims $48,000 by Sunday: the flush wiped out leveraged "
    "longs, forced sellers are spent, and spot buyers are defending $45,000."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate self-check before writing: 1-160 chars, single non-blank line, UTF-8.
    if not (1 <= len(LINE) <= 160):
        print(f"error: line is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back self-check: the file must be byte-identical to the line,
    # with no trailing newline and no extra content.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= 160) or back != back.strip():
        print("error: read-back failed the gate", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
