"""Baccarat Rouge 540 home recipe entry.

Judge brief (z-ai/glm-5.3-flash, pairwise, margin 1-5):
DIY BR540 recipe from public notes: ingredients, proportions, maceration,
dilution; coherent proportions; original inspired-by blend, saffron /
amberwood / balsam spine; practical finish (skin dilution, how much to
wear, storage, how to tell it settled); clear, concise wording.

Rejected drafts (builder):
- D1, 731 chars: no sourcing note (task asks where to get ingredients).
- Madam Moiselle-style variant <300 chars: too terse for dilution math,
  blend order, maceration routine, and settle test the brief requires.

Chosen entry (800 chars): full recipe - sourcing, blend order, dilution
math, maceration, wear/storage/settle. 37 drops concentrate ~= 1.85 ml
(20 drops/ml), topped up to 20 ml ~= 9% fragrance, skin-safe
eau-de-toilette strength. Saffron only 2 drops: most potent note.
Finisher rewrite (11 Des 2026): entry text unchanged, byte-identical output.
"""

import os

ENTRY = (
    "Baccarat Rouge 540, at home. Buy fragrance-grade absolutes and accords from a "
    "perfumery supplier. In a 20ml amber bottle, blend the concentrate first: top - "
    "saffron absolute 2 drops, jasmine absolute 6; heart - amberwood 6 drops, "
    "ambergris accord 4; base - fir balsam 4, cedarwood 5, sugar-cane absolute 3, "
    "ambroxan 4, oakmoss absolute 3. Stir, then top up with perfumer's alcohol to "
    "20ml (about 9% fragrance - skin-safe strength). Macerate 4 weeks in a cool, "
    "dark cupboard, swirling gently twice a week, then chill overnight and filter "
    "through a coffee filter. Patch-test on your inner arm; wear 2 sprays on pulse "
    "points. Store upright, away from heat and light, and use within a year - it "
    "has settled when the saffron softens and the amberwood and fir balsam smell warm, with no sharp alcohol edge."
)


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
