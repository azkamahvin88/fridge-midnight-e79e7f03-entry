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


def _check_single_line(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(char) < 32 for char in line):
        raise ValueError("entry line must not contain control characters")


def _check_length(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def _check_one_sentence(line: str) -> None:
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry line must be one complete sentence")
    # Exactly one sentence: no sentence terminator may appear before
    # the final character, so "One. Two." is rejected, not just
    # a missing final punctuation mark.
    body = line[:-1]
    if any(mark in body for mark in (".", "!", "?")):
        raise ValueError("entry line must be exactly one sentence")


def validate(line: str) -> None:
    _check_single_line(line)
    _check_length(line)
    _check_one_sentence(line)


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
