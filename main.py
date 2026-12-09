#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work.
"""
import os

# The sealed gate accepts exactly one line of 1-140 UTF-8 characters.
# One excuse, one machine-logic mechanism (a deadlock), one second beat.
EXCUSE = "My morning routine deadlocked — the coffee needed the mug, the mug needed the coffee, and neither would go first until noon."


def main():
    text = EXCUSE.strip()
    if not text or "\n" in text or len(text) > 140:
        raise ValueError("entry must be one line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
