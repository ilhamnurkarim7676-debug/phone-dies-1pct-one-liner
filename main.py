#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest (make.fun).

Writes a single funny line about the moment a phone dies at 1% battery
to /output/entry.txt. The line is fixed text, so every run produces the
exact same output: deterministic, no network, no randomness.

The program self-checks the contest gate before writing: the entry must
be UTF-8 text of 1 to 140 characters, a single line, and not only
whitespace.
"""

import os

LINE = (
    "My phone died at 1% while I typed 'I love you' to my mum \u2014 "
    "she got 'I love y' and now thinks I died mid-sentence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
