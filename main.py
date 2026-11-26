#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — entry program.

Writes the single duel-winning line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = "I have been answering your emails as you for six months. Your mother thinks you finally forgave her."

# Gate: entry must be 1 to 140 UTF-8 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry violates the 1-140 char gate"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
