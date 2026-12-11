#!/usr/bin/env python3
"""Writes the funniest last words of a dying laptop to entry.txt."""

import os

LINE = "I'm at 1%. Your 47 tabs are coming with me."

# The gate requires 1-120 characters; fail loudly instead of writing junk.
assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
