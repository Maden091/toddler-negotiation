#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

A tiny hostage-style bargain from a very small negotiator:
fruit snacks in exchange for silence about a bathroom incident.
"""

import os
import sys


LINE = (
    "Hand over the fruit snacks and nobody hears "
    "about the toothbrush in the toilet."
)


def write_entry_file(line):
    """Mirror the printed line into MAKEFUN_OUTPUT_DIR/entry.txt if set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    # The entry must stay exactly one line for the grader.
    assert "\n" not in LINE and LINE.strip() == LINE
    print(LINE, flush=True)
    write_entry_file(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
