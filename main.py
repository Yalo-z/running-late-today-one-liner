#!/usr/bin/env python3
"""Running Late Today: write one funny excuse for being late."""

import os
from pathlib import Path

ENTRY = (
    "I'm late because I left on time, which my cat interpreted as a "
    "hostage negotiation and sat on my shoes until I paid in treats."
)
LIMIT = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line within the limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
