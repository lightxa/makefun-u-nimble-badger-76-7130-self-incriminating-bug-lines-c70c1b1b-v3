import os
from pathlib import Path

ENTRY = "Bug: Fitness app gave me a marathon medal after I left my watch in the washing machine."


def validate(entry: str) -> str:
    """Return the entry unchanged after enforcing the one line limit."""
    if not entry or entry.strip() != entry:
        raise ValueError("Entry must be non-empty without surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be one line")
    if len(entry) > 200:
        raise ValueError("Entry exceeds 200 characters")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
