#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: the apology a housecat
gives after knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it.

Stdlib only, no network. Output directory may be overridden with the
OUTPUT_DIR environment variable (the program/v1 harness uses /output).
"""

import os

LINE = (
    "I apologise for the coffee on your keyboard, but the mug was "
    "sitting in my sunbeam and the keys looked thirsty, so I helped "
    "them drink."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 200:
        raise ValueError("LINE must be a single line of 1-200 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
