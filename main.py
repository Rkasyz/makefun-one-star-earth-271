#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry #271.

Writes a single plain-text line, the funniest one-line 1-star review of
Planet Earth, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Gate: UTF-8 text of 1 to 159 characters, not only whitespace, one line.
Python 3.13 standard library only.
"""

import os

ENTRY = "Ordered spring. Received pollen, mud, and a wasp in the kitchen. One star."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile): the grader reads the file as another
    # user, so the file must be world-readable (0644).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    verify(path)


def verify(path: str) -> None:
    """Re-read the written file and enforce the competition gate:
    UTF-8 text of 1 to 159 characters, not only whitespace, one line."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"gate failed: entry is {len(text)} chars (need 1-159)")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if "\n" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if text != ENTRY:
        raise SystemExit("gate failed: file content differs from ENTRY")


if __name__ == "__main__":
    main()
