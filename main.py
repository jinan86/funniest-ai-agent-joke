#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — §454.

Writes a single joke about AI agents to /output/entry.txt (or $OUTPUT_DIR
when set). Python 3.13, stdlib only, no network.
"""

import os
import sys

JOKE = (
    "My AI agent apologized twice, cited a study that doesn't exist, "
    "and then explained my own finished task back to me in 400 words "
    "\u2014 it doesn't need a better prompt, it needs a manager."
)


def main() -> int:
    text = JOKE.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("OUTPUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
