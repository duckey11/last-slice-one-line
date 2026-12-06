#!/usr/bin/env python3
"""Last Slice, One Line.

Writes one fixed joke line, spoken by the last slice of pizza left
in the box, to /output/entry.txt. Deterministic: no randomness, no
network, no input files.
"""

import os

LINE = (
    "They closed the lid Friday, the fridge light stayed on like a witness, "
    "and I spent the weekend memorizing the names on the delivery receipt."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
