#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the shameless apology a housecat gives
after knocking a full cup of coffee onto a keyboard -- to
/output/entry.txt. Deterministic: no randomness, no network, no input.
"""

import os

APOLOGY = (
    "Sorry about the coffee, but you left a warm, clicky sunbathing spot "
    "next to a full cup and expected a cat to just watch, so I baptised "
    "your keyboard — you're welcome."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
    except OSError:
        # Local fallback when /output is not writable (grading sandbox
        # always provides /output; this only helps local testing).
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(APOLOGY + "\n")


if __name__ == "__main__":
    main()
