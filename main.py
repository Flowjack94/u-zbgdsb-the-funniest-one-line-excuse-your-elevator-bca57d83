#!/usr/bin/env python3
"""Writes the elevator's one-line excuse to the output entry file."""
import os
from pathlib import Path

ENTRY = (
    "I stopped between 7 and 8 because Kevin from 7 mashes my alarm "
    "like a doorbell, then calls me temperamental \u2014 so now he can "
    "explain that to an audience."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
