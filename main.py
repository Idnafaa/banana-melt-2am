#!/usr/bin/env python3
"""
2 AM Three-Ingredient Snack: the Banana Melt.

Exactly three things a half-asleep person plausibly owns: a tortilla,
peanut butter, and a ripe banana. Dry-toasting keeps the washing-up to
one pan, the banana turns jammy against the crisp shell, and the short
rest is the difference between dessert and a mouth injury.
"""

import os

# The complete shopping list. Nothing else goes in, not even oil.
INGREDIENTS = ("1 flour tortilla", "2 tablespoons peanut butter", "1 ripe banana")

STEPS = (
    "Spread the peanut butter over the tortilla, slice the banana "
    "lengthwise and lay it on one half, then fold.",
    "Toast in a dry pan over medium heat for about 2 minutes per side, "
    "until crisp with golden spots and the banana turns jammy.",
    "Rest 1 minute so it doesn't lava your mouth, cut in half, and eat "
    "warm over the sink.",
)
SIGN_OFF = "One pan, no plate, maximum midnight glory."


def recipe_text() -> str:
    """Title, the three ingredients, the steps, and the sign-off."""
    shopping = ", ".join(INGREDIENTS)
    method = " ".join(STEPS)
    return (
        f"2 AM Banana Melt. Ingredients (exactly three): {shopping}. "
        f"{method} {SIGN_OFF}"
    )


def serve() -> None:
    text = recipe_text()
    if not text.strip() or not 1 <= len(text) <= 600:
        raise ValueError(f"recipe is {len(text)} chars; gate allows 1-600")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    serve()
