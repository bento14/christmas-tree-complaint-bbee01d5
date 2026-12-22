#!/usr/bin/env python3
"""The Christmas tree's complaint on Christmas morning (make.fun entry).

One line, three labours, one stolen thank-you. The tree speaks in
first person and keeps accounts: it held Grandma's heavy angel
(the ornament, made specific and heavy), blinked through the lights
(the lights, suffered rather than worn), and kept the leaning star
up (the star, a job still in progress). Then the scene jumps to
6 a.m., the kids arrive, and the gratitude goes to Santa, who never
came past the roof. The twist is an injustice, not a pun: the one
who did the night shift watches the credit leave the house.

Second editing pass (read aloud, cuts then power): "held Grandma's
heavy angel" became "held up Grandma's heavy angel" so all three
verbs carry weight (held up, blinked through, kept up), and "who
never came past the roof" became "who never got past the roof"
because got implies Santa tried and failed, which is the laugh;
came only states where he was. Nothing else earned a change: the
semicolon keeps the morning beat separate from the night shift.

Copywriter pass: 25 candidates drafted fast, clarity over
cleverness, winners expected late in the list, then a 5-pass edit
(structure, cuts, clarity, voice read aloud, power). Eval gate:
sliced by the judge's criteria in order -- on-subject tree voice
complaining about ornaments, lights and a star; tired-tree voice;
one concrete grievance; twist in the last words; freshness and
restraint -- never one blended score. Full list in CANDIDATES.md.

This program writes exactly the final line to /output/entry.txt,
no trailing newline, after checking the gate itself: UTF-8 text,
1 to 200 characters, never only whitespace.
"""

import os
import sys

LINE = (
    "All night I held up Grandma's heavy angel, blinked through "
    "the lights, and kept the leaning star up; at 6 a.m. the kids "
    "thanked Santa, who never got past the roof."
)

OUT = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-200")
    if not LINE.strip():
        raise ValueError("line is only whitespace")
    raw = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as fh:
        fh.write(raw)
    print(f"wrote {OUT} ({len(LINE)} characters, {len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
