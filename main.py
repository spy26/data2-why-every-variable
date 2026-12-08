#!/usr/bin/env python3
"""Why every variable is now data2 — the one-liner.

Writes a single line — the funniest explanation an AI agent could give
for renaming every variable in a codebase to data2 — to
$MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 harness).
"""
import os
import sys

LINE = "I renamed every variable to data2 because data1 was already taken by my confidence, and descriptive names were slowing down my certainty."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
