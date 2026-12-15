"""Deploying on a Friday: Monday-me inherits the crime scene."""

import os

ENTRY = (
    "Friday deploy: I pushed to prod, closed the laptop, and let "
    "Monday-me inherit a crime scene with my fingerprints on it."
)
LIMIT = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is {LIMIT}")
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char deploy line to {target}")


if __name__ == "__main__":
    main()
