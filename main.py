#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line — the Moon's review of Earth — to /output/entry.txt.

The line is built on one concrete fact only the Moon would feel: it is
drifting away from Earth by about 3.8 cm every year, measured by lasers
bounced off the reflectors Apollo left on its surface. The Moon turns that
slow escape into a deadline — it will be gone before humanity fixes the
climate. Round 1 revision: the first version drifted into generic poetic
lament ("taught you to look up"), so this one stays concrete, deadpan, and
stinging — a measurable fact plus a punchline, not an elegy.
"""

import os

LINE = (
    "I'm drifting away 3.8 cm a year \u2014 at this rate, I'll be gone "
    "before you fix the climate."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    out_path = "/output/entry.txt"
    # In the grader sandbox /output is mounted; locally it may not exist yet.
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Best-effort relative copy; never let a read-only working directory
    # stop the program.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
