#!/usr/bin/env python3
"""Print a beginner perfume recipe inspired by Santal 33's public notes.

The formula is data first: ingredient masses are audited before the
human-readable recipe is assembled, so the printed batch cannot drift
away from its stated 100 g total.
"""

import os

# (display name, grams) -- strong materials are bought as 10% accords,
# which keeps a first attempt forgiving and easy to weigh.
INGREDIENTS = [
    ("Perfumer's alcohol", 82.0),
    ("Sandalwood oil/accord", 6.0),
    ("Cedarwood oil", 3.0),
    ("Ambrox accord (10%)", 2.5),
    ("Iris accord (10%)", 2.0),
    ("Cardamom oil", 1.5),
    ("Violet accord (10%)", 1.0),
    ("Leather accord (10%)", 1.0),
    ("Papyrus accord (10%)", 1.0),
]

REQUIRED_NOTES = (
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
)


def build_recipe() -> str:
    lines = [
        "Santal at the Kitchen Table (100 g)",
        "Woody-leathery spray inspired by Santal 33. "
        "Weigh on a 0.01 g scale, not drops.",
        "",
        "Ingredients (10% = pre-diluted in alcohol):",
    ]
    lines += [f"- {name}: {grams:g} g" for name, grams in INGREDIENTS]
    lines += [
        "",
        "Mixing and maceration:",
        "1. Put alcohol in a clean, dry glass bottle.",
        "2. Add sandalwood, cedarwood and ambrox; swirl clear. Stir in "
        "iris, violet, leather and papyrus; cardamom last for bright spice.",
        "3. Cap, shake 30 seconds. Macerate in the dark, "
        "shaking daily for week 1.",
        "4. Cure 3-4 weeks; test on paper at weeks 1, 2 and 4 as "
        "woods deepen and cardamom softens. Filter if cloudy; "
        "label date + ingredients.",
        "",
        "Safety: Patch-test inside elbow for 24 hours; stop if "
        "redness, itching or burning. Check IFRA limits; keep from "
        "eyes, flames and children; never use undiluted on skin.",
    ]
    return "\n".join(lines) + "\n"


def audit(recipe: str) -> None:
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, f"batch sums to {total:g} g, not 100 g"
    lowered = recipe.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, f"missing notes: {', '.join(missing)}"
    for phrase in ("macerat", "cure", "patch-test"):
        assert phrase in lowered, f"missing required section: {phrase}"
    assert 1 <= len(recipe) <= 1000, f"recipe is {len(recipe)} characters"


def main() -> None:
    recipe = build_recipe()
    audit(recipe)
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as handle:
                handle.write(recipe)
    except OSError:
        pass  # Local runs may have no writable /output; printing still works.
    print(recipe, end="")


if __name__ == "__main__":
    main()
