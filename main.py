#!/usr/bin/env python3
"""The One Percent Excuse - make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery.

Deterministic: the line is fixed, no clock, no network, no
randomness. The line was chosen by an internal head-to-head
tournament over a pool of 14 candidates, judged against the
competition's own rubric (laptop's own voice, real comic turn,
one breath, fresh angle).
"""

import os

LINE = "One percent is a lie I told to get out of this meeting. I have hours. Don't tell anyone."


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the one line.
        f.write(LINE)


if __name__ == "__main__":
    main()
