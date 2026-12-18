"""One Line: The Fridge at Midnight.

Writes the entry line to /output/entry.txt, exactly as the competition
rules require: one sentence, UTF-8, between 1 and 280 characters.
"""

import os
import sys

LINE = (
    "I opened the fridge at midnight, ate cake straight from the box, "
    "then smoothed the frosting flat so morning-me couldn't build a case."
)

MAX_CHARS = 280
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry line must be one complete sentence")


def main() -> int:
    validate(LINE)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
