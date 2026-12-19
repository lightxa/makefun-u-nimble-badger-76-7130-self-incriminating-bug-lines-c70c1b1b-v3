"""Self-incriminating bug line entry.

The program is intentionally deterministic: it always writes the same
single authored line to the make.fun output directory. It performs no
network access, uses no randomness, and reads no input files.
"""

from __future__ import annotations

import os
from pathlib import Path


ENTRY = (
    "Bug: Fitness app gave me a marathon medal after I left my watch "
    "in the washing machine."
)
MAX_ENTRY_LENGTH = 200
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry: str) -> str:
    """Return the entry after checking the one-line contest constraints."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_ENTRY_LENGTH}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def resolve_output_dir() -> Path:
    """Resolve the output directory from the environment or the default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return DEFAULT_OUTPUT_DIR


def write_entry(entry: str, output_dir: Path) -> Path:
    """Write the validated entry plus one trailing newline and return its path."""
    checked_entry = validate_entry(entry)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(f"{checked_entry}\n", encoding="utf-8")
    return output_path


def main() -> int:
    """Write the deterministic entry and report where it was written."""
    output_path = write_entry(ENTRY, resolve_output_dir())
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
