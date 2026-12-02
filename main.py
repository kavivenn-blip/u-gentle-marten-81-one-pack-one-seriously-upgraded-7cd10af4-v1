#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry program (V1).

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Deterministic: no input, no network, no randomness, stdlib only.
"""

import os

TEXT = """Crisp-Black-Garlic Miso Noodles
Broth: 1 pack chicken instant noodles (85 g) + sachet, 500 ml water, 1 tbsp miso, 1 tsp chilli crisp. Protein: 80 g sliced chicken thigh. Veg: 1 bok choy (60 g); 50 g mushrooms. Egg: 1 large egg. Toppings: 2 spring onions, 1 tsp sesame, 1/2 lime.
1. Boil 500 ml water; cook the egg 6 min, cool, peel, halve — yolk runny.
2. Brown 15 g butter + 2 tsp black garlic, 3 min on medium, till crisp; fry miso till dark, then chilli crisp, water, sachet; boil.
3. Add noodles, chicken, mushrooms, bok choy; simmer 3 min on medium-high, stirring once, until noodles are tender and chicken is cooked.
4. Serve; halve the egg over the noodles, yolk running in, then onions, sesame, lime.
Variations: (1) Swap chicken for tofu, fried golden. (2) Swap lime for 1 tbsp rice vinegar; whisk 1 tsp peanut butter into the broth.
Tips: (1) Noodles only 3 min — still cooking. (2) Crisp the black garlic first; that edge is the upgrade. (3) Eat at once, before noodles go soggy."""

OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
