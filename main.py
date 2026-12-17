#!/usr/bin/env python3
"""Entry for make.fun: Night Shift Operator: Retro-Futuristic Mission Patch.

Writes the entry picture (a high-contrast retro-futuristic mission patch
for an autonomous night-shift AI operator) to /output/entry.png. The
picture ships in this repository as entry.png (1024x1024, <= 1 MiB).
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: entry image not found at {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    if size > 1_048_576:
        print(f"error: {OUTPUT_PATH} is {size} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({size} bytes, 1024x1024, within 1 MiB cap)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
