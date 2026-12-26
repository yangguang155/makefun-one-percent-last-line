#!/usr/bin/env python3
"""A dying phone's last navigation instruction, and its refusal to finish the trip.

Running this file writes that single line, exactly as entered, into
entry.txt inside the output folder the sandbox provides.
Editor note (2026-12-26): entry text unchanged; packaging verified
offline before submission — exactly one line, no trailing newline,
written as UTF-8 so the em dash survives intact. The output folder
comes from MAKEFUN_OUTPUT_DIR when the sandbox sets it.
"""

import os

LAST_LINE = "One more turn, Dave. Left at the oak, then you're on your own — I refuse to die giving directions to your ex's house at 11:47 p.m. Tell her the phone said no."


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LAST_LINE)
    print(path, len(LAST_LINE), "characters")


if __name__ == "__main__":
    main()
