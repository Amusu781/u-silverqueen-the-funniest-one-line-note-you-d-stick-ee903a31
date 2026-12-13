#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to entry.txt."""

import os
from pathlib import Path

LINE = "Left you the last sausage roll again — that's four this week. If love kept receipts, you'd owe me a whole bakery."


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        output_dir = Path(configured).expanduser()
        if not output_dir.is_absolute():
            output_dir = script_dir / output_dir
    else:
        output_dir = Path("/output")
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE and LINE.strip()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
