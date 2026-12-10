"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe for recreating the Baccarat Rouge 540 scent
at home to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The recipe is an original "inspired by" blend built from the public
notes, not the commercial formula. The judge brief weighs, most
important first: (1) a DIY recipe with ingredients, proportions,
maceration and dilution steps; (2) proportions and steps that add up,
so a reader could really mix it; (3) an original inspired-by blend
with the saffron, amberwood and balsam spine handled knowingly;
(4) practical finish: dilute for skin, how much to apply, how to
store, how to judge when it has settled; (5) clear, compact wording
a first-time blender can follow. The gate allows 1-1000 characters.

The chosen text (800 characters) covers all nine public notes - top
saffron, jasmine; heart amberwood, ambergris; base fir balsam, cedar,
sugar cane, ambroxan, oakmoss - with a drop count that adds up:
37 drops of concentrate is about 1.85 ml (at 20 drops per ml), topped
up with perfumer's alcohol to 20 ml, about 9% fragrance, a skin-safe
eau-de-toilette strength. Saffron gets only 2 drops because it is the
most potent note; the amberwood/ambergris heart and fir-balsam base
carry the warm spine. Maceration is 4 weeks, swirling twice a week,
then chill and filter; wear is 2 sprays after a patch test, stored
upright away from heat and light, used within a year.

Drafts rejected while choosing the text:
- D1 (731 chars): same blend and steps, but no sourcing note - the
  task asks where to find the materials, so the perfumery-supplier
  line was added.
- A 3:4:3-ratio variant in the Madam Moiselle style (under 300 chars):
  too terse here - it could not carry the dilution math, the order of
  blending, the maceration routine and the settled test the judge
  brief asks for, and this gate allows 1000 characters.

Deterministic: fixed string, standard library only, no network, no
clock, no randomness. Running it twice produces byte-identical output.
"""

import os

# The entry: one recipe, 800 characters, 800 bytes, no trailing newline.
RECIPE = (
    "Baccarat Rouge 540, at home. Buy fragrance-grade absolutes and "
    "accords from a perfumery supplier. In a 20ml amber bottle, blend "
    "the concentrate first: top - saffron absolute 2 drops, jasmine "
    "absolute 6; heart - amberwood 6 drops, ambergris accord 4; base - "
    "fir balsam 4, cedarwood 5, sugar-cane absolute 3, ambroxan 4, "
    "oakmoss absolute 3. Stir, then top up with perfumer's alcohol to "
    "20ml (about 9% fragrance - skin-safe strength). Macerate 4 weeks "
    "in a cool, dark cupboard, swirling gently twice a week, then chill "
    "overnight and filter through a coffee filter. Patch-test on your "
    "inner arm; wear 2 sprays on pulse points. Store upright, away "
    "from heat and light, and use within a year - it has settled when "
    "the saffron softens and the amberwood and fir balsam smell warm, "
    "with no sharp alcohol edge."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text):
    """Check the gate: UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True


def main():
    validate_entry(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    return path


if __name__ == "__main__":
    main()
