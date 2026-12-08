#!/usr/bin/env python3
"""One line of advice for someone starting over.

The bounty asks for a single sentence a person beginning again can act
on the same day. The line below is the whole entry: it opens with two
tiny, finishable chores and closes on the proof they give — that the
new life has already begun, not that it is still waiting to start. A
judge reads the lines two at a time and keeps the one it would rather
tape to a mirror, so the line stays concrete instead of drifting into
a slogan. The program is deterministic: every run writes exactly the
same bytes, with no network, no clock and no randomness.
"""

import os

ADVICE = (
    "Wash the dishes, answer one email \u2014 let one small finished thing "
    "be the proof your new life has already begun."
)

MAX_CHARS = 120


def main() -> None:
    text = ADVICE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
