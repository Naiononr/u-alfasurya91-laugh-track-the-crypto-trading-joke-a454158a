#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest.

Writes a single joke about crypto and trading life to /output/entry.txt:
a trader brags in the group chat about selling at the top, the chart
dumps first, and the bag becomes a museum with only one visitor.

The line is written to be judged on the competition's own brief:
  1. One-line joke about crypto and trading life, with a clear setup
     (bragging about selling at the top) and a turn (the chart dumps
     first).
  2. Lands a real laugh: the payoff rewards the setup — the bag is
     now a museum, and the braggart is its only visitor.
  3. True to trading life: the group chat, the chart, the bag — a
     recognisable detail a trader would repeat to a friend.
  4. Tight phrasing, no throat clearing, punchline at the end.
  5. Holds up on a second read.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "I told the group chat I'd sell at the top \u2014 the chart dumped "
    "first, and now my bag is a museum where I'm the only visitor."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip() and text, "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
