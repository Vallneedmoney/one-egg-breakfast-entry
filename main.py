#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

Writes the single entry line to /output/entry.txt.
Standard library only; deterministic, byte-identical output on every run.
"""
import os

ENTRY = (
    "Scatter a handful of parmesan in a dry hot pan, crack your one egg "
    "onto it, 2 minutes: a shattering, salty cheese skirt under a jammy "
    "yolk you hear before you taste."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
