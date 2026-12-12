#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1-200 characters, not only white space, on a single line. This program
validates the line against that gate before writing, and writes
atomically (temp file + rename) so a partial file can never be read
as the entry.
"""

import os
import sys
import tempfile

ENTRY = (
    "It works on my machine because I hardcoded localhost:3000, "
    "and at 9:04 our CEO applauded my laptop, not production."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> None:
    """Raise ValueError unless `line` satisfies the competition gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
