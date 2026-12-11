#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line -- the excuse that comes right after
"it works on my machine" when it fails everywhere else --
to /output/entry.txt, and nowhere else.
"""

import os

LINE = (
    "because the CDN was still serving last Tuesday's build, "
    "and the CEO refreshed the page at 9 a.m. sharp."
)


OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
