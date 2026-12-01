#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one single-sentence fortune cookie line of wisdom for a human
living in 2026 to /output/entry.txt (or output/entry.txt when /output
is not writable).
"""

import os

ENTRY = "Look up — the life beside you does not come with a replay button."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 80 characters,
# not only white space, and a single sentence of fortune cookie wisdom.
assert 1 <= len(ENTRY) <= 80, "entry outside the sealed 1-80 char gate"
assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
