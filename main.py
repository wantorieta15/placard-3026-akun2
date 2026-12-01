"""Placard from 3026: a museum wall card from the year 3026 explaining
one ordinary 2026 household object to future archaeologists.

Writes exactly one sentence to entry.txt. Pure standard library only.
"""

import os

ENTRY = (
    "Robot vacuum cleaner, 2026: a flat disc that roamed the home alone, "
    "mapping rooms it never understood, bumping chair legs and swallowing "
    "charging cables until its owner freed it from beneath the sofa and "
    "returned it to its dock to rest."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
