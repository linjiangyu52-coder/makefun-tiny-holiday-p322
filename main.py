"""Borrowed-Minute Day: a tiny holiday for today.

The competition asks for one invented holiday -- a name plus a one-line
way to celebrate it -- in at most 140 characters, written by this
program to /output/entry.txt.

The idea: everyone is short on time, so the holiday lends you some.
Borrow one minute from tomorrow, spend it doing absolutely nothing on
purpose, and repay the loan with a smile. No props, no preparation,
and it works on even the busiest day.
"""

import os
import sys

MAX_CHARACTERS = 140

HOLIDAY_NAME = "Borrowed-Minute Day"
CELEBRATION = (
    "borrow one minute from tomorrow, spend it doing absolutely "
    "nothing, then repay it with a smile."
)

ENTRY = f"{HOLIDAY_NAME}: {CELEBRATION}"


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry text is {len(text)} characters, "
            f"over the {MAX_CHARACTERS} character limit"
        )


def write_entry(text: str) -> str:
    """Write the entry to the harness output path and return that path.

    OUTPUT_PATH overrides the destination for local testing; if the
    default /output directory is not writable (a plain local run), the
    entry lands in ./entry.txt instead of crashing.
    """
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        directory = os.path.dirname(output_path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        if "OUTPUT_PATH" in os.environ:
            raise
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text)
    return output_path


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
