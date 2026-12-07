#!/usr/bin/env python3
"""Emit the Friday ship lie chosen for this entry, and nothing else."""

from pathlib import Path

LINE = (
    "It's only a config change, so shipping it Friday can't "
    "possibly take the whole product down with it."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()

# Chosen line: 100 characters, inside the 140-character gate.
# The lie works because a config change sounds harmless on Friday.
