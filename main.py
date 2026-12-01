#!/usr/bin/env python3
"""The Funniest Gym Excuse — v3: one line of text to /output/entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR when set, else /output.
Writes exactly one line, UTF-8, then chmods only the file it created (0644).
Python 3.13 standard library only.
"""

import os

LINE = (
    "My protein shaker's been fermenting in the car since Tuesday, "
    "and I'm not going back to the gym until it apologises first."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
