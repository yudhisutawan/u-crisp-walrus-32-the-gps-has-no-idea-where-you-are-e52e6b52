#!/usr/bin/env python3
"""Entry for 'The GPS Has No Idea Where You Are' (make.fun).

Writes exactly one joke line — the voice of a GPS unit speaking to a driver
who is completely lost — to /output/entry.txt. Stdlib only, deterministic.

Design note: the line is the GPS losing *itself*, not the driver — a true
inversion of the premise. The calm self-correction ("No, wait —") keeps the
register of a real navigation unit, and the punch ("lost me first") lands on
the first read and gets better once the reversal is seen coming. No
recalculating cliché, no detour gag, no lake joke: the freshest idea in a
16-candidate field (8 Hermes + 8 local), unbeaten 7–0 in the round-robin.
See CANDIDATES.md and TOURNAMENT.md.
"""

import os

LINE = "I think I've lost you. No, wait \u2014 I think I've lost me first."

# Tournament note: runner-up was the local candidate "I have rerouted you
# three times. I am now just following you and calling it a route." (6-1,
# losing only to this line, by a hair). It is the recorded backup in
# TOURNAMENT.md if a resubmit is ever needed. This line won because it is
# the shortest in the field (61 characters / 63 bytes) and the only one whose
# joke is the device losing itself — which also helps the byte tie-break.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
