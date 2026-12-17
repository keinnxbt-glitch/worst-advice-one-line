#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (make.fun).

Writes a single confessional line to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
Judge: on-topic advice actually followed, genuinely funny, specific
advice plus hint of damage, original angle, punch and rhythm.
No input, no network, no environment reads: the line is baked in.
"""

import os

# Final after self-review against the judge criteria: the advice is
# quoted verbatim, "I did" makes the following explicit, and the
# damage escalates in threes (stranger, goat, pyramid scheme) so the
# last words carry the punch. 130 characters, inside the 140 gate.
LINE = (
    "'Say yes to everything,' said my life coach. I did. Now I'm "
    "best man for a stranger, godfather to a goat, and in a pyramid scheme."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "must be one line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
