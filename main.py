#!/usr/bin/env python3
"""Write the deterministic Friday-deploy entry to make.fun's output folder."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Friday deploy: all 37 tests passed, then the cache took Friday off and "
    "handed 12,000 customers a 404 page.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    with output_path.open("w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
