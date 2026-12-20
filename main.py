import os
from pathlib import Path

NEGOTIATION = "I'll put on actual pants if you blame Dad for the hallway glitter."


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, otherwise /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{NEGOTIATION}\n", encoding="utf-8")
    print(NEGOTIATION)


if __name__ == "__main__":
    main()
