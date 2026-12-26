#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note.

Writes the single entry line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

# Seventy characters, inside the 1-to-180 gate: the pot is
# nearly empty, and calling two drops "enough" is the sting.
NOTE = "Two drops left. Bold of you to call that 'enough for the next person.'"


def write_note() -> Path:
    """Write NOTE as entry.txt and return where it landed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(NOTE, encoding="utf-8")
    return entry_path


def main() -> None:
    write_note()


if __name__ == "__main__":
    main()
