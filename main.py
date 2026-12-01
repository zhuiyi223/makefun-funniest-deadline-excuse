#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun Mini entry.

Writes a single line (at most 120 characters) to /output/entry.txt.
Nothing is built and nothing runs beyond this: the entry is the line itself.
"""

import os

LINE = "The deadline was never the problem — my laptop updated, my Wi-Fi died, and my cat sat on the keyboard. In that order."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
