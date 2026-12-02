#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry program (V1).

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Deterministic: no input, no network, no randomness, stdlib only.
"""

import os

TEXT = """Brown-Butter Miso Noodles
Broth: 1 pack chicken instant noodles (85 g) + sachet, 500 ml water, 1 tbsp white miso, 1 tsp chilli crisp. Protein: 80 g sliced chicken thigh. Veg: 1 bok choy (60 g), halved; 50 g mushrooms, sliced. Egg: 1 large egg. Toppings: 2 spring onions; 1 tsp sesame; half a lime.
1. Boil 500 ml water on high; cook the egg 6.5 min, cool, peel and halve.
2. Brown 15 g butter on medium, 2 min; stir in miso, chilli crisp, water and sachet; boil.
3. Add noodles, chicken, mushrooms and bok choy; simmer 3 min on medium-high, stirring once, until noodles are tender and chicken is cooked.
4. Serve in a bowl; top with egg, spring onions, sesame and lime.
Variations: (1) Swap chicken for 80 g firm tofu, fried golden first. (2) Swap lime for 1 tbsp rice vinegar and whisk 1 tsp peanut butter into the broth.
Tips: (1) Noodles only 3 min — they keep cooking in the hot broth. (2) Brown butter first for nutty depth no sachet gives. (3) Eat at once, so noodles never sit and turn soggy."""

OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
