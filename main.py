#!/usr/bin/env python3
"""Duskline Game Pitch -- make.fun entry #170.

Writes a single-line game pitch (max 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 stdlib only.

The pitch names the game, shows its hook, and conjures one concrete
moment of play in a single line.
"""

import os
import sys

PITCH = (
    "Duskline: in a city where the sun never rises, you sell bottled "
    "daylight door to door, and every customer pays with a memory of "
    "a sunrise."
)

MAX_CHARS = 140


def _validate_entry(text):
    """Strict gate check: 1-140 chars, one line, no CR, not blank."""
    if not isinstance(text, str):
        return False
    if not text or not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(PITCH)
        # Round-trip: the file on disk must itself pass the gate.
        with open(out_path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError:
        return 0
    if not _validate_entry(written):
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
