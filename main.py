#!/usr/bin/env python3
"""One Percent, One Last Line — make.fun entry."""

import os
from pathlib import Path

LINE = "Last words: try texting your ex from 2022 with my last 1% and I'll die mid-send. On purpose."


def validate(line: str) -> str:
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if len(line) > 159:
        raise ValueError(f"line is {len(line)} characters; limit is 159")
    stripped = line.strip()
    if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ("'", '"'):
        raise ValueError("line must not be wrapped in quotes")
    return line


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
