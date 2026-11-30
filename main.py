"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: scene-first, one concrete held image (my own reflection in
the gym's glass doors), and the payoff lands on the last few words.
"""

import os

LINE = (
    "I drove to the gym, caught my own reflection in the glass doors, "
    "and decided that man needed a nap, not a workout."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: leave the file readable.
    # Never chmod the /output directory itself (the grader owns it).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
