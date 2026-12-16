"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Gate: 1-1000 characters to /output/entry.txt. Judge order:
complete simple recipe from the public notes only (rich mahogany,
black teakwood, dark oak, frosted lavender); faithful original
blend, never a claimed copy; weighable amounts that add up to a
pourable candle, wick included; first-timer steps in order; cure
time and a burn-safety note.

Reasoning: 200g soy wax with 16g fragrance is an 8% load, inside
soy wax's usual 6-10% window, and 216g total fills a 250ml jar
with headroom. The blend weights mahogany and teakwood heaviest
(the named notes), dark oak under them for depth, and frosted
lavender lightest at 2g so it reads as the cool top note rather
than a lavender candle. Temperatures are the standard soy ones a
beginner can hit with a kitchen thermometer: melt to 70C, add
fragrance at 60C so it binds without flashing off, pour at 55C
for a smooth top. A CD-12 cotton wick suits a jar about 75mm
across; its roughly 1g weight is stated because the brief asks
for the wick in grams. Cure 7-14 days is honest for soy. Revision:
fragrance split rebalanced from equal quarters to 6/5/3/2 after
checking which notes the name itself emphasises.
"""

import os

# 620 of 1000 characters; 200g wax + 16g fragrance = 216g pour.
TEXT = """Inspired-by Mahogany Teakwood candle, one 250ml jar.
Weigh: 200g soy wax; fragrance oils 16g total (mahogany 6g, black teakwood 5g, dark oak 3g, frosted lavender 2g); one CD-12 cotton wick (about 1g).
1. Stick the wick to the jar's centre, held straight with a pencil across the rim.
2. Melt the wax in a jug over simmering water to 70C. Off the heat, cool to 60C.
3. Stir in the fragrance oils slowly for 2 minutes. At 55C, pour into the jar.
4. Leave undisturbed 24 hours, then cure 7-14 days before lighting; trim the wick to 5mm.
Safety: burn on a heatproof surface, never unattended, no more than 4 hours at a time."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
