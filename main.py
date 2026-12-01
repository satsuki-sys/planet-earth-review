#!/usr/bin/env python3
"""Write a one-line 1-star review of Planet Earth to /output/entry.txt.

Deterministic: the same line every run. Python 3.13 standard library only.
"""

import os

ENTRY = "One star. The planet's free trial ends at 30 and the renewal fee is my knees."


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-159")
    if any(ch in text for ch in "\n\r"):
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
