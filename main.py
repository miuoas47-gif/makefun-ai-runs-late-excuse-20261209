#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes exactly one line -- a fresh, funny excuse for why the AI runs
late -- to $OUTPUT_DIR/entry.txt (default "output"), then exits 0.
Deterministic: the same bytes on every run. Stdlib only, no network,
no reads outside the repo. The output is a single line ending in
exactly one newline, so it stays valid as a one-line entry.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I stopped to fact-check my own excuse, "
    "then got into a heated argument with myself about the results."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
