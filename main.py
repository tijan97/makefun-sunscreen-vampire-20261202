#!/usr/bin/env python3
"""Sell sunscreen to a vampire: one sharp, funny, convincing line.

Stdlib only. Writes exactly one line (1-199 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "SPF 50: one dab and sunrise stops being a death sentence "
    "\u2014 buy it, and brunch o'clock finally saves you a seat."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
