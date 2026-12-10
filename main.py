#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one original inspired-by DIY recipe to /output/entry.txt.
Stdlib only. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, falling
back to /input and /output.
"""

import os

ENTRY = (
    "Baccarat Rouge 540 \u2014 Home Recipe (inspired-by, 30 ml EDP, 20%)\n"
    "Blend 120 drops of concentrate in a 30 ml glass bottle (20 drops = 1 ml, so 6 ml): "
    "saffron absolute 10% 4 drops, jasmine absolute 12, amberwood oil 24, "
    "ambroxan 10% solution 24 as the ambergris accord, fir balsam 12, cedarwood 24, "
    "ethyl maltol 10% solution 16 for the sugar-cane sweetness, oakmoss absolute 10% 4. "
    "Add 24 ml perfumer's alcohol, cap and shake 30 seconds.\n"
    "Macerate 4 weeks in the dark at room temperature, shaking twice a week; "
    "the sharp saffron edge softens and the sugar and woods round out. "
    "It is settled when a strip's dry-down smells of warm amber over dry cedar, with no raw alcohol.\n"
    "Patch-test one spray on your inner arm and wait 24 hours. "
    "Alcohol is flammable: no flame or heat, and mix with the window open.\n"
    "Wear 2 sprays on pulse points. Store cool, dark and upright. "
    "The bottle learns patience from you, and teaches it back."
)


def main():
    # Gate guard: 1-1000 chars, no trailing newline, UTF-8.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert not ENTRY.endswith("\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
