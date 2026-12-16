#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack entry.

Writes one short recipe to /output/entry.txt: a three-ingredient
midnight snack a half-awake person can actually make.
"""

import os

RECIPE = """The Mug Brownie You Eat Standing Up

Three ingredients:
1. 3 tablespoons Nutella
2. 2 tablespoons flour
3. 1 egg

Steps:
1. Beat the egg in a mug with a fork.
2. Stir in the Nutella and flour until no dry streaks remain.
3. Microwave 60 seconds, no more: top just set, middle still soft.

Eat warm from the mug with the same fork, standing at the counter like
everyone does at 2 AM. It tastes like the fudgy center of a brownie
someone else baked for you. One mug, one fork, nothing else to wash.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
