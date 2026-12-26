#!/usr/bin/env python3
"""Dark Espresso Gourmand — an inspired-by Black Opium kitchen perfumery recipe.

Builds the entry text from structured recipe data (ingredient grams, steps,
maceration, safety) and writes it to /output/entry.txt as UTF-8 with no
trailing newline, per the competition gate (1-1000 characters).
"""

import os

# --- Recipe data -------------------------------------------------------------

TITLE = "Dark Espresso Gourmand"
BATCH_GRAMS = 30.0
CONCENTRATE_PCT = 20
BASE_GRAMS = 24.0
BASE_DESCRIPTION = "perfumer's alcohol (96% ethanol)"

# Concentrate ingredients, in descending order of weight: (grams, name).
INGREDIENTS = [
    (1.6, "roasted coffee bean CO2"),
    (1.2, "vanilla absolute"),
    (0.8, "dark patchouli"),
    (0.7, "Atlas cedarwood"),
    (0.6, "jasmine sambac"),
    (0.4, "orange blossom"),
    (0.4, "pear accord"),
    (0.3, "pink pepper"),
]

WHY_IT_WORKS = (
    "Pushing coffee CO2 above vanilla and backing it with dry patchouli "
    "and cedar keeps the roast bitter and inky, never syrupy."
)

STEPS = (
    "Weigh oils into a clean amber bottle, swirl gently to blend, "
    "add alcohol, cap, and invert 10 times."
)

MACERATION = (
    "Rest in a cool, dark cupboard for 4 weeks, shaking weekly so the "
    "bitter coffee and vanilla fuse."
)

SAFETY = (
    "Dilute 1 drop in carrier oil and patch-test on your inner forearm "
    "for 24-48 hours before wearing; avoid broken skin and eyes."
)


# --- Assembly ----------------------------------------------------------------

def format_grams(grams):
    """Format a gram amount with one decimal place, e.g. 1.6 -> '1.6g'."""
    return f"{grams:.1f}g"


def concentrate_total():
    return round(sum(grams for grams, _name in INGREDIENTS), 10)


def build_entry():
    """Assemble the full recipe text from the structured data above."""
    ingredient_line = ", ".join(
        f"{format_grams(grams)} {name}" for grams, name in INGREDIENTS
    )
    lines = [
        f"{TITLE} ({BATCH_GRAMS:.0f}g EdP, {CONCENTRATE_PCT}% concentrate)",
        f"Base: {format_grams(BASE_GRAMS)} {BASE_DESCRIPTION}.",
        f"Concentrate ({format_grams(concentrate_total())}): {ingredient_line}.",
        f"Why it works: {WHY_IT_WORKS}",
        f"Steps: {STEPS}",
        f"Macerate: {MACERATION}",
        f"Safety: {SAFETY}",
    ]
    return "\n".join(lines)


def check_recipe_math():
    """Verify the formula adds up before anything is written.

    The concentrate must sum to exactly 6.0g (20% of the batch) and the
    concentrate plus the alcohol base must sum to the full 30.0g batch.
    A mismatch means an ingredient weight was mistyped, so fail loudly
    instead of emitting a recipe that does not balance.
    """
    concentrate = concentrate_total()
    if concentrate != 6.0:
        raise ValueError(f"concentrate must sum to 6.0g, got {concentrate}g")
    batch = round(concentrate + BASE_GRAMS, 10)
    if batch != BATCH_GRAMS:
        raise ValueError(f"batch must sum to {BATCH_GRAMS}g, got {batch}g")
    expected_pct = round(concentrate / BATCH_GRAMS * 100)
    if expected_pct != CONCENTRATE_PCT:
        raise ValueError(
            f"concentrate is {expected_pct}%, not {CONCENTRATE_PCT}%"
        )
    # Ingredients are listed heaviest-first so the dominant coffee note
    # reads first; guard against a reordering that buries it.
    weights = [grams for grams, _name in INGREDIENTS]
    if weights != sorted(weights, reverse=True):
        raise ValueError("ingredients must be listed heaviest-first")
    if INGREDIENTS[0][1] != "roasted coffee bean CO2":
        raise ValueError("coffee CO2 must lead the concentrate")
    # Every ingredient must contribute a positive amount; a zero or
    # negative weight would still let the totals balance if another
    # weight were inflated to compensate, hiding a mistyped formula.
    for grams, name in INGREDIENTS:
        if grams <= 0:
            raise ValueError(f"ingredient {name!r} must be > 0g, got {grams}g")
    # The bitter-roast character depends on coffee outweighing vanilla;
    # if vanilla caught up, the scent would turn syrupy (see WHY_IT_WORKS).
    by_name = dict((name, grams) for grams, name in INGREDIENTS)
    coffee = by_name["roasted coffee bean CO2"]
    vanilla = by_name["vanilla absolute"]
    if coffee / vanilla <= 1:
        raise ValueError(
            f"coffee:vanilla ratio must exceed 1, got {coffee / vanilla:.2f}"
        )


def validate(text):
    """Enforce the competition gate: UTF-8, 1-1000 chars, no trailing newline."""
    check_recipe_math()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    # Assembly must not silently drop an ingredient: every named
    # concentrate component has to appear in the finished text.
    missing = [name for _grams, name in INGREDIENTS if name not in text]
    if missing:
        raise ValueError(f"ingredients missing from entry text: {missing}")


def main():
    text = build_entry()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
