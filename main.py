"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), then verifies the written file is
byte-identical to the entry text plus a trailing newline.

Python 3 standard library only. No network access. Deterministic.
"""

import os
import sys

ENTRY = (
    "Object 47, a 2026 television remote control with forty-one buttons "
    "its owners pressed eleven times a day, was recovered from inside "
    "the sofa it was aimed at, where it had lived for three years."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(ENTRY) < MIN_LENGTH or len(ENTRY) > MAX_LENGTH:
        print(
            "error: entry is %d characters, outside the 1-280 range"
            % len(ENTRY),
            file=sys.stderr,
        )
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        print("error: written file does not match entry text", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
