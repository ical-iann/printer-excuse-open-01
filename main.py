#!/usr/bin/env python3
"""Write the entry line for The Printer Excuse Open."""

import os
from pathlib import Path


LINE = "The printer saw 'FINAL_v7_REAL' in the filename, panicked, and entered witness protection as 'Offline'."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
