#!/usr/bin/env python3
"""cat-life-review-01: the cat's one-line review of its human's life choices.

Python 3.13, stdlib only. No network, no randomness, no time.
Writes exactly one line (and nothing else) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints the same line to stdout.
Deterministic: repeated runs produce byte-identical output.
"""

import os

LINE = (
    "You traded sleep for money, money for things, and things for a person "
    "who left \u2014 meanwhile I napped in the sun, and somehow I'm the lazy one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
