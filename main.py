#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe that recreates the Baccarat Rouge 540 scent
at home from its public notes to /output/entry.txt (1-1000 chars, UTF-8).
"""

import os

RECIPE = """BACCARAT ROUGE 540 AT HOME - inspired-by EDP, 10 ml
An original inspired-by blend, not the commercial formula.

CONCENTRATE - in a 10 ml amber bottle, in this order:
Top: saffron absolute 10% - 4 drops; jasmine absolute - 8 drops.
Heart: amberwood accord 10% - 10 drops; ambergris tincture 3% - 10 drops.
Base: fir balsam absolute - 8 drops; cedarwood Virginia - 12 drops; ambroxan 10% - 12 drops; oakmoss absolute 10% - 4 drops; ethyl maltol 10% (sugar-cane sweetness) - 6 drops.
74 drops = 3.7 ml. Top up to 10 ml with perfumer's alcohol; shake.

MACERATE 4 weeks, cool and dark, shaking daily in week 1.

DILUTE: 3 ml concentrate + 7 ml perfumer's alcohol = 10 ml eau de toilette, about 11%. Rest 48 hours. Ready when the alcohol edge fades and the scent turns smooth and sweet.

WEAR: 1-2 sprays on pulse points. Patch-test one drop on your inner arm; wait 24 hours. Store upright in amber glass, cool and dark. Materials: any perfumery supplier (Perfumer's Apprentice, Creating Perfume)."""


def main():
    # Gate: the sealed scorer only accepts 1-1000 chars of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, "entry must be 1-1000 chars, got %d" % len(RECIPE)
    RECIPE.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
