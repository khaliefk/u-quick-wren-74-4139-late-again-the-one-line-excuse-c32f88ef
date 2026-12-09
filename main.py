#!/usr/bin/env python3
"""Write one excuse for arriving late to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late, the 8:10 bus was on time, so I missed it waiting for it to be late."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
