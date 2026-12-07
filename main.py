#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to /output/entry.txt: the day the world ends,
followed by a short funny reason. Stdlib only, no network, no input.
"""

import os

LINE = (
    "February 29, 2028: the world ends when the calendar "
    "repossesses leap day for four years of missed payments."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
