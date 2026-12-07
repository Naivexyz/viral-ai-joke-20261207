#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original AI-themed one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

JOKE = "The AI promised to replace me at work, but it still needs me to click 'I'm not a robot' before every shift."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    stripped = JOKE.strip()
    if not stripped or len(stripped) > 280 or "\n" in stripped:
        print("joke violates the one-line / 280-char rule", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(stripped + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"wrote {len(JOKE)}-character joke to {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
