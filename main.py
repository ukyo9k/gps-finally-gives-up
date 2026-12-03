#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment
it finally gives up on you, to /output/entry.txt.
"""

import os
import sys

# The line: the GPS confesses it has been guessing all along, quietly
# blames the driver for the same, then quits on the spot.
ENTRY = "I've been guessing since the second left, and honestly, so have you. You're on your own now."


def main() -> int:
    out_path = os.environ.get("GPS_ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
