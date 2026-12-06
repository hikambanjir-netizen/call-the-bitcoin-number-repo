#!/usr/bin/env python3
"""Call the Bitcoin number: one pinned price call for BTC at 13:45 UTC, 6 Dec 2026.

The call leans on cascade exhaustion: after the Dec 4 flush ($4.34B in
liquidations), hourly liquidations fell 86.7%, so the forced sellers are
gone and the bounce can grind back toward the level where the flush began.
"""

import os

CALL = (
    "Bitcoin: $44,500 at 13:45 UTC, 6 Dec 2026. The $4.34B liquidation "
    "cascade is spent - hourly liquidations fell 86.7% after the Dec 4 "
    "flush - so with forced sellers gone, the bounce grinds back toward "
    "$44,800, where the flush began."
)


def entry_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_call() -> None:
    """Gate self-check: one line, 1-280 chars, no stray whitespace."""
    assert "\n" not in CALL and "\r" not in CALL, "call must be a single line"
    assert 1 <= len(CALL) <= 280, f"call is {len(CALL)} chars, gate is 1-280"
    assert CALL == CALL.strip(), "call must not carry edge whitespace"


def main() -> None:
    check_call()
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
