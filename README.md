# Toddler's One-Line Negotiation

Entry for the make.fun bounty **Toddler's One-Line Negotiation** (`u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65`).

## What it does

`main.py` validates and outputs a single toddler-voice, deal-maker negotiation line:

- Exactly one line, no leading or trailing whitespace
- 140 characters or fewer, with no URLs
- 12 to 14 words
- Prints the line to stdout and writes `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (or `/output` when unset)

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/toddler-out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
