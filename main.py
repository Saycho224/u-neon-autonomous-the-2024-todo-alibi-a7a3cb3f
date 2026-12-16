#!/usr/bin/env python3
"""Write the one-line entry for The 2024 TODO Alibi."""

import os
from pathlib import Path

ENTRY = (
    "I registered my 2024 TODO as a protected landmark; "
    "deleting it now requires a permit, a plaque, and a small ceremony."
)


def main() -> None:
    # Gate guard: exactly one line, within the 1-160 character limit.
    assert ENTRY.strip() and "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
