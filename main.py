#!/usr/bin/env python3
"""The Funniest Gym Excuse — v2.

Writes one line: the funniest excuse for skipping the gym today.
Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise /output/entry.txt.
"""

import os
import sys

LINE = (
    "The lift to the gym floor broke, so I'd have to climb four flights "
    "of stairs just to reach the StairMaster, and the universe is clearly "
    "mocking me."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
