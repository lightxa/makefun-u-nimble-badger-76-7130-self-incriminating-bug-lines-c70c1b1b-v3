#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line (variant 3).

The complaint sounds like the fitness app invented an achievement,
until the final words reveal the reporter left the watch somewhere
that shakes for a living. Distinct from variant 1 (deleted photos)
and variant 2 (the cat's paw): here the blunder is laundry, and the
turn lands on the last two words.
"""

import os
from pathlib import Path

MAX_ENTRY_LENGTH = 200

ENTRY = (
    "Bug: Fitness app gave me a marathon medal after I left "
    "my watch in the washing machine"
)


def main() -> None:
    if not ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > MAX_ENTRY_LENGTH:
        raise ValueError("Entry must be one non-blank line of at most 200 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
