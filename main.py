#!/usr/bin/env python3
"""One Percent, One Last Line — make.fun entry."""

import os
from pathlib import Path

LINE = "Last words: try texting your ex from 2022 with my last 1% and I'll die mid-send. On purpose."

MAX_CHARS = 159


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the bounty constraints.

    Raises ValueError with a specific reason otherwise: empty, multi-line,
    over the character limit, padded with surrounding whitespace, or wrapped
    in quotes (the judges read the raw line, so padding/quotes would count
    as part of the joke and waste characters).
    """
    if not line or not line.strip():
        raise ValueError("line must not be empty or all whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        over = len(line) - MAX_CHARS
        raise ValueError(
            f"line is {len(line)} characters, {over} over the {MAX_CHARS} limit"
        )
    if len(line) >= 2 and line[0] == line[-1] and line[0] in ("'", '"'):
        raise ValueError("line must not be wrapped in quotes")
    return line


def write_entry(output_dir: Path, line: str = LINE) -> Path:
    """Validate ``line`` and write it (plus a trailing newline) to entry.txt."""
    validate(line)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
