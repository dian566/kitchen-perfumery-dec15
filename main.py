#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Kitchen Perfumery: An Inspired-by
La Vie Est Belle Recipe".

One short DIY perfume recipe (30.0 g total) built only from the
public notes: blackcurrant and pear on top; iris, jasmine and
orange blossom at the heart; praline, vanilla, patchouli and tonka
bean at the base. Fragrance oils total 4.5 g (15% of the batch),
topped up with 25.5 g perfumer's alcohol. Written to
/output/entry.txt. Deterministic: no randomness, no clock, no
network, no input.
"""

from pathlib import Path

ENTRY = """Pear & Praline, Kitchen-Belle 30.0g (original inspired-by La Vie Est Belle, public notes only)
Top: blackcurrant accord 0.6g, pear accord 0.8g.
Heart: iris/orris oil 0.5g, jasmine oil 0.5g, orange blossom oil 0.4g.
Base: praline accord 0.7g, vanilla oil 0.6g, patchouli oil 0.2g, tonka bean oil 0.2g.
Plus perfumer's alcohol 25.5g. Total 30.0g.
Mix: on a 0.1g kitchen scale, weigh base oils into a clean glass bottle first, then heart, then top; swirl 30 seconds. Add the alcohol, cap, and shake gently 1 minute.
Macerate: rest capped in a dark cupboard 14 days, shaking once a day for the first week; then pour into a spray bottle. It smells sweetest after day 10.
Safety: patch-test one spray on your inner wrist and wait 24 hours before wearing; stop use if it irritates."""

OUT_FILE = Path("/output/entry.txt")
LIMIT = 800  # the bounty gate: UTF-8 text of 1 to 800 characters


OILS_G = [0.6, 0.8, 0.5, 0.5, 0.4, 0.7, 0.6, 0.2, 0.2]  # top, heart, base
ALCOHOL_G = 25.5
NOTES = ("blackcurrant", "pear", "iris", "jasmine", "orange blossom",
         "praline", "vanilla", "patchouli", "tonka")


def check(text: str) -> str:
    """Refuse anything the gate or the brief would reject.

    Gate: UTF-8, 1..800 characters, not only whitespace. Brief:
    every public note named, every amount in grams, the amounts
    adding up to a mixable 30.0 g batch a kitchen scale can weigh
    (nothing under 0.2 g), mixing before maceration, and exactly
    one patch-test safety note closing the recipe.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    for note in NOTES:
        if note not in text:
            raise ValueError(f"public note missing from recipe: {note}")
    for grams in OILS_G + [ALCOHOL_G]:
        if f"{grams}g" not in text:
            raise ValueError(f"amount {grams}g not stated in recipe")
        if grams < 0.2:
            raise ValueError(f"{grams}g is too small to weigh at home")
    total = round(sum(OILS_G) + ALCOHOL_G, 1)
    if total != 30.0 or "Total 30.0g" not in text:
        raise ValueError(f"amounts add to {total}g, not the stated 30.0g")
    if not (text.find("Mix:") < text.find("Macerate:") < text.find("Safety:")):
        raise ValueError("steps must run mix, then macerate, then safety")
    if text.count("patch-test") != 1:
        raise ValueError("exactly one patch-test safety note")
    if not text.rsplit("\n", 1)[-1].startswith("Safety: patch-test"):
        raise ValueError("the safety note must close the recipe")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    recipe = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(recipe, encoding="utf-8")
    print(recipe)
    print(f"[{len(recipe)}/{LIMIT} chars, 30.0g total]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
