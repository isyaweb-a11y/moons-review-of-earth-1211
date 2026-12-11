#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line to /output/entry.txt (1-140 chars, UTF-8): the Moon,
after four billion years of watching Earth, filing its review.

The moment: the Moon has done the same job since before there was
anyone to notice — pulling the tides, twice a day, without a day off.
What it got back, after all that time, is a flag planted in its dust,
one bootprint, and a species down below that points telescopes at it
and writes it love songs. The review writes itself: patient, a little
bitter — and the sting lands harder when the Moon stops thanking Earth
for the attention and starts billing it for the tides.
"""

import os

ENTRY = (
    "Four billion years of tides, and all I get is a flag, a footprint, "
    "and a species that stares back and calls me romantic."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
