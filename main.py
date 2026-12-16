"""Kitchen candle: original inspired-by mahogany teakwood recipe.

Writes one DIY recipe (<=1000 chars) to entry.txt in the output dir.
Built only from public notes: rich mahogany, black teakwood, dark oak,
frosted lavender. Not any brand's proprietary formula.
"""

import os

RECIPE = """MAHOGANY TEAKWOOD, KITCHEN VERSION

My own inspired-by blend, public notes only: rich mahogany, black
teakwood, dark oak, frosted lavender. No brand formula.

One 250 ml jar, about 70 mm wide:
- 200 g soy container wax
- 16 g fragrance (8% load): 6 g mahogany, 5 g black teakwood,
  3 g dark oak, 2 g frosted lavender
- 1 ECO-10 cotton wick, tabbed, for a 70 mm jar
Total poured: 216 g. Plus jug, thermometer, wick holder.

1. Stick the wick dead centre; hold it upright.
2. Melt wax in a jug in simmering water, to 75-80C.
3. Off heat, cool to 65C. Stir in all 16 g fragrance a full
   2 minutes so it binds, not sweats out later.
4. Pour slowly at 55-60C, leaving a finger of headspace.
5. Cool untouched 24 hours: no moving, no lid.
6. Cure 10 days before first burn; soy needs the wait.
7. Trim wick to 5 mm before every burn.

Safety: never leave it burning unattended; keep clear of drafts,
kids, pets and anything flammable.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
