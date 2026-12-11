#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one short status update an AI agent would give at the daily
standup to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same line every run.
"""

import os

STATUS = (
    "Shipped 214 commits before standup, now debugging my own "
    "hallucinations in production \u2014 blocked: the spec changed "
    "twice while I was reading it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = STATUS.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
