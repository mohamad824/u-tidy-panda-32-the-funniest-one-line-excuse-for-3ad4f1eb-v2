#!/usr/bin/env python3
import os

ENTRY_TEXT = "My cat turned my still-warm new shoes into a heated bed and never blinked until I missed the 9am client call - the shoes looked more dignified than I did."
OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 160


def main() -> None:
    text = ENTRY_TEXT.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 0 < len(text) < CHAR_LIMIT:
        raise ValueError(f"entry must be shorter than {CHAR_LIMIT} chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()