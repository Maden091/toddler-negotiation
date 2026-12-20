"""Toddler's One-Line Negotiation entry for make.fun."""

from __future__ import annotations

import os
from pathlib import Path
import re

NEGOTIATION_LINE = (
    "One tiny nap costs three gummy bears, zero socks, or my teddy testifies."
)

MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(r"https?://|www\.", re.IGNORECASE)


def validate_line(line: str) -> str:
    """Validate formatting, length, and word-count rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("Negotiation line must be a single line.")
    if line != line.strip():
        raise ValueError("Negotiation line must not have leading or trailing whitespace.")
    if "\t" in line or "  " in line:
        raise ValueError("Negotiation line must use single spaces only.")
    if len(line) == 0 or len(line) > MAX_CHARS:
        raise ValueError(f"Line length must be between 1 and {MAX_CHARS} characters.")
    if URL_PATTERN.search(line):
        raise ValueError("Negotiation line must not contain URLs.")
    words = line.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Expected {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}."
        )
    return line


def resolve_output_dir() -> Path:
    """Use MAKEFUN_OUTPUT_DIR when set, otherwise /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    line = validate_line(NEGOTIATION_LINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(f"{line}\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
