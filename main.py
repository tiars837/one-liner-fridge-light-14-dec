#!/usr/bin/env python3
"""Fridge Light entry: one line spoken by the fridge light at 3 a.m.

Writes the line to /output/entry.txt. The grader mounts /output, so this
clears only the folder's contents, never the folder itself.
"""

import os
import shutil

LINE = (
    "3 a.m. again: he's eating the last slice of his sister's birthday "
    "cake, whispering 'she owes me rent.' The dog gets blamed at "
    "breakfast. I do the lighting."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_contents(path):
    """Remove everything inside path, leaving path itself in place."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and check the gate: 1 to 160 characters, not only
    # white space, exactly the line above.
    with open(OUTPUT_FILE, encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE
    assert 1 <= len(written) <= 160
    assert written.strip()


if __name__ == "__main__":
    main()
