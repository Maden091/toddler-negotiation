import os
from pathlib import Path

NEGOTIATION_LINE = (
    "I'll eat two carrots if you seal my crayon record, plus sticker royalties."
)


def write_output(line: str) -> None:
    """Write the entry line to entry.txt in the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(f"{line}\n", encoding="utf-8")


def main() -> None:
    print(NEGOTIATION_LINE)
    write_output(NEGOTIATION_LINE)


if __name__ == "__main__":
    main()
