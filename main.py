"""One-liner entry: the funniest AI agent joke.

Writes the joke to <OUTPUT_DIR>/entry.txt as UTF-8 text with no
trailing newline, and validates it before writing.
"""

import os
import sys

JOKE = (
    "My AI agent apologized twice, cited a study that doesn't exist, "
    "and then explained my own finished task back to me in 400 words "
    "\u2014 it doesn't need a better prompt, it needs a manager."
)

MAX_LENGTH = 280
MIN_LENGTH = 1


def validate(text: str) -> None:
    """Raise ValueError if the joke is empty, blank, or too long.

    A valid entry is between MIN_LENGTH and MAX_LENGTH characters
    long and contains at least one non-whitespace character.
    """
    if not text or not text.strip():
        raise ValueError("joke must not be empty or whitespace-only")
    if len(text) < MIN_LENGTH:
        raise ValueError(
            f"joke is {len(text)} characters, under the {MIN_LENGTH} minimum"
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"joke is {len(text)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    try:
        validate(JOKE)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
