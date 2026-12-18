#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (make.fun).

Deterministic, standard library only: no network, no random,
no clock, no model call. Writes one recipe text to entry.txt
in $MAKEFUN_OUTPUT_DIR (default /output).

Design (researched before building): Black Opium's public
architecture is a bright pear / pink-pepper / orange-blossom
top, a black-coffee and jasmine heart, and a vanilla-led
patchouli / cedar base. Only those eight public notes are
used, so nothing is invented. Coffee (0.7g) and vanilla
(0.8g) are half of the 3.0g oils in one 20.0g bottle at
15%, every amount a 0.1g step a kitchen scale can weigh,
layers in top/heart/base order, patch test last. An
original inspired-by blend, not the proprietary formula.
"""

import os
import sys

# (layer, ingredient label as printed, grams)
INGREDIENTS = [
    ("Top", "pear accord", 0.3),
    ("Top", "pink pepper oil", 0.1),
    ("Top", "orange blossom absolute", 0.3),
    ("Heart", "black coffee absolute", 0.7),
    ("Heart", "jasmine absolute", 0.4),
    ("Base", "vanilla absolute", 0.8),
    ("Base", "patchouli oil", 0.2),
    ("Base", "cedarwood oil", 0.2),
]
ALCOHOL_G = 17.0
TOTAL_G = 20.0

ENTRY = (
    "Black Opium-inspired kitchen perfume (20g, original blend, "
    "not the formula): Top: pear accord 0.3g, pink pepper oil "
    "0.1g, orange blossom absolute 0.3g. Heart: black coffee "
    "absolute 0.7g, jasmine absolute 0.4g. Base: vanilla "
    "absolute 0.8g, patchouli oil 0.2g, cedarwood oil 0.2g. "
    "3.0g oils, coffee and vanilla are half, plus perfumer's "
    "alcohol 17.0g (15%). 1) Use cosmetic-grade materials; warm "
    "thick absolutes in your hands, tare a 30ml amber spray "
    "bottle on a 0.1g scale, and weigh in base, heart, then "
    "top, taring after each addition. 2) Add alcohol, cap, "
    "shake 30 seconds; label with date and ingredients. "
    "3) Macerate 14 days in a dark cupboard, shaking daily "
    "for the first 7, until pear sparkle settles into "
    "coffee-vanilla over white flowers; rest 2 days if "
    "cloudy, then coffee-filter if sediment remains. Safety: "
    "flammable, keep from flames, eyes, children and broken "
    "skin; follow each supplier's skin limit. Patch test "
    "inside one elbow for 24 hours; do not use if it itches "
    "or reddens."
)


def validate(entry):
    """Fail loudly if the recipe breaks gate or formula rules."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # gate requires UTF-8 text

    oils = round(sum(g for _, _, g in INGREDIENTS), 10)
    if oils != 3.0 or round(oils + ALCOHOL_G, 10) != TOTAL_G:
        raise ValueError("oils + alcohol must total 20.0g")
    if round(oils / TOTAL_G * 100) != 15:
        raise ValueError("concentration must be 15%")
    for layer, label, grams in INGREDIENTS:
        if round(grams * 10) != grams * 10:
            raise ValueError("amounts must be weighable in 0.1g steps")
        if f"{label} {grams:.1f}g" not in entry:
            raise ValueError(f"missing gram amount for {label}")
    if "perfumer's alcohol 17.0g" not in entry:
        raise ValueError("alcohol amount missing")

    layer_totals = {
        layer: round(sum(g for lay, _, g in INGREDIENTS if lay == layer), 10)
        for layer in ("Top", "Heart", "Base")
    }
    if layer_totals != {"Top": 0.7, "Heart": 1.1, "Base": 1.2}:
        raise ValueError("layer ratio must stay 0.7 : 1.1 : 1.2 grams")

    duo = sum(g for _, label, g in INGREDIENTS
              if "coffee" in label or "vanilla" in label)
    if round(duo, 10) != 1.5 or round(duo / oils, 10) != 0.5:
        raise ValueError("coffee + vanilla must be half the oils")
    if max(INGREDIENTS, key=lambda item: item[2])[1] != "vanilla absolute":
        raise ValueError("vanilla must be the largest single material")

    # Exactly the eight public notes, nothing invented.
    if len(INGREDIENTS) != 8:
        raise ValueError("recipe must use exactly the 8 public notes")
    for note in ("pear", "pink pepper", "orange blossom",
                 "black coffee", "jasmine", "vanilla",
                 "patchouli", "cedar"):
        if note not in entry:
            raise ValueError(f"public note missing: {note}")

    markers = ["Top:", "Heart:", "Base:", "1)", "2)", "3)",
               "Safety:", "Patch test"]
    positions = [entry.index(m) for m in markers]
    if positions != sorted(positions):
        raise ValueError("layers, steps, safety, patch test out of order")
    if not entry.endswith("reddens."):
        raise ValueError("patch-test note must close the recipe")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
