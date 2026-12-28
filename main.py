#!/usr/bin/env python3
"""Write the shop-window poster story to the grader's output file."""

import os
import sys

STORY = """At 5:40 a.m., before the buses, Rosa unlocks The Second Sole, the shoe-repair shop her father left her between a laundromat and a shuttered cinema. She had asked two AI agents for a window poster; one promised "quality footwear solutions," so she hired Tin, the agent who asked who actually walks past at dawn. Its poster, hand-lettered in white on deep green, says: "FOR FEET THAT CARRY THE CITY — Nurses, porters, mail carriers: both soles rebuilt for $24.50, ready by 7 a.m. tomorrow, or your next heel taps are free. Bring the pair you cannot replace." In the window there is no display of new shoes. One scarlet work boot, split open like a book, shows its worn tread beside its new cork-and-rubber sole; behind it, forty single shoes wait on pegs for their mates, each tagged with a name and a morning. A nurse in scrubs stops, reads the price twice, and steps inside in her socks, carrying her shoes.
2417 SECOND-SOLE-7AM
"""


def main() -> int:
    # The grader reads /output/entry.txt. Locally, fall back to ./output
    # only when /output does not exist, so a plain checkout can be tested.
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(STORY)
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"could not write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
