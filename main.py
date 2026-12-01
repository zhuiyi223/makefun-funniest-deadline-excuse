#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun Mini entry.

Writes a single line (at most 120 characters) to /output/entry.txt.
Nothing is built and nothing runs beyond this: the entry is the line itself.
"""

import os

LINE = "The deadline was never the problem — my laptop updated, my Wi-Fi died, and my cat sat on the keyboard. In that order."

def main():
    # The gate's rule, checked before writing: 1-120 characters, not only whitespace.
    if not (1 <= len(LINE) <= 120 and LINE.strip()):
        raise SystemExit("entry line must be 1-120 characters, not only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(LINE)

if __name__ == "__main__":
    main()
