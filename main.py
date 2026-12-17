#!/usr/bin/env python3
"""Iced Matcha Latte in Grams: emits the layered recipe."""
import os

MATCHA_LINES = [
    "Iced matcha latte (350 g glass)",
    "Ceremonial matcha 4 g, water 40 g at 75 C, cold milk 180 g, honey 12 g, ice 110 g.",
    "1. Sift matcha into a bowl, add the water, whisk in a fast W motion 20 seconds until glossy with fine foam.",
    "2. Stir honey into the milk in the glass, fill with ice.",
    "3. Pour matcha slowly over a spoon's back so it layers green over white; stir before drinking.",
    "Tip: water above 80 C turns matcha bitter; 75 C keeps it sweet and vivid.",
]


def whisk_and_pour() -> None:
    assert len("\n".join(MATCHA_LINES)) <= 500  # gate: at most 500 characters
    counter = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(counter, exist_ok=True)
    glass = os.path.join(counter, "entry.txt")
    with open(glass, "w", encoding="utf-8") as drink:
        drink.write("\n".join(MATCHA_LINES) + "\n")


if __name__ == "__main__":
    whisk_and_pour()
