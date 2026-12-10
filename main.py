#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one original inspired-by DIY recipe to /output/entry.txt.
Stdlib only. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, falling
back to /input and /output.
"""

import os

ENTRY = (
    "Baccarat Rouge 540 \u2014 Home Recipe (inspired-by, 30 ml EDP, 20%)\n"
    "Blend 120 drops in a bottle (20 drops = 1 ml, so 6 ml): "
    "saffron absolute 10% 4 drops, jasmine absolute 12, amberwood oil 24, "
    "ambroxan 10% solution 24 as the ambergris accord, fir balsam 12, cedarwood 24, "
    "ethyl maltol 10% solution 16 for sweetness, oakmoss absolute 10% 4. "
    "That is 1 part saffron, 3 jasmine, 6 amberwood, 6 ambroxan, 3 fir balsam, "
    "6 cedarwood, 4 ethyl maltol, 1 oakmoss \u2014 30 parts, 4 drops per part. "
    "Add 24 ml perfumer's alcohol, shake 30 seconds.\n"
    "Macerate 4 weeks in the dark at room temperature, shaking twice weekly; "
    "the edge softens. Chill 0\u20134 \u00b0C 24 hours, filter through coffee paper. "
    "Settled when a strip smells of warm amber over dry cedar, no raw alcohol, no haze.\n"
    "Patch-test one spray on your inner arm and wait 24 hours. "
    "Alcohol is flammable: no flame or heat, and mix with the window open.\n"
    "Wear 2 sprays on pulse points. Store cool, dark, upright. "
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
