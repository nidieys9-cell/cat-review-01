#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt and prints it to stdout. Deterministic: the same
line every run.
"""

import os
import sys

# Competition hard gate: entry must be a single line of 1-199 chars.
MAX_CHARS = 199
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "He sold his best hours to a glowing rectangle, "
    "bought my salmon with the change, "
    "and lets his dates sleep in my sunbeam. "
    "Verdict: loved, but badly managed."
)


def validate(line):
    """Enforce the competition's entry gate before writing anything."""
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_CHARS:
        print(
            f"error: entry line is {len(line)} chars, exceeds "
            f"the {MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        sys.exit(1)


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
