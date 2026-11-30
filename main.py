"""The Funniest Gym Excuse — clean-room rebuild.

Writes one single-line excuse for skipping the gym today to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same fixed line on every run.
Gate: the line is a single line of 1-200 characters, so it passes the
sealed scorer's validity check (UTF-8, 1-200 chars, not only whitespace).
"""

import os

LINE = (
    "I drove to the gym, circled the car park twice, and then my phone "
    "autocorrected 'leg day' to 'lie down' \u2014 so I took it as a sign "
    "and drove home."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
