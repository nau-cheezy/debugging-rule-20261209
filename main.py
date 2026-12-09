#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — print the one-sentence entry.

The entry is a single sentence: never trust a green checkmark — assert
the actual effect (row written, file exists, message delivered), not just
the exit code, because silent success is the hardest bug to catch. The
same line is written to $MAKEFUN_OUTPUT_DIR/entry.txt for the grader.
"""
import os
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_CHARS = 200


def read_entry() -> str:
    """Return the entry line exactly as submitted.

    The entry lives in entry.txt next to this file, so the printed line is
    always the submitted line. The bounty caps the rule at 200 characters:
    fail loudly instead of silently shipping an over-long entry.
    """
    entry = ENTRY_FILE.read_text(encoding="utf-8").strip()
    if not entry:
        raise SystemExit("entry.txt is empty")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    return entry


def main() -> None:
    entry = read_entry()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    # The grader reads /output as another user: the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(out_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
