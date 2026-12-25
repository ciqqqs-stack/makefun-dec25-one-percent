#!/usr/bin/env python3
"""Tests for the one-percent last-line entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import LINE, validate

HERE = Path(__file__).resolve().parent


def test_line_constraints():
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters; limit is 159"
    assert not (LINE[0] == LINE[-1] and LINE[0] in ("'", '"')), "no wrapping quotes"
    assert validate(LINE) == LINE


def test_validate_rejects_bad_lines():
    for bad in ["", "   ", "two\nlines", "x" * 160, "'wrapped'", '"wrapped"']:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate should have rejected: {bad!r}")


def test_entry_txt_matches():
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    assert text == LINE + "\n"


def test_main_writes_output():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(HERE / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert written == LINE + "\n"
        assert LINE in result.stdout
        assert str(len(LINE)) in result.stdout


if __name__ == "__main__":
    test_line_constraints()
    test_validate_rejects_bad_lines()
    test_entry_txt_matches()
    test_main_writes_output()
    print(f"All tests passed. Line is {len(LINE)} characters.")
