#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt and prints it to stdout. Deterministic: the same
line every run.
"""

import os

LINE = (
    "He sold his best hours to a glowing rectangle, "
    "bought my salmon with the change, "
    "and lets his dates sleep in my sunbeam. "
    "Verdict: loved, but badly managed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
