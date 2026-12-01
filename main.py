#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one 100 g pack of instant ramen (any savoury flavour) into a rich,
balanced bowl that still tastes of itself.

Broth boost: 1 tbsp white miso, 1 tsp light soy, 1 tsp toasted sesame oil,
1 tsp rice vinegar, 1 tsp honey, 1/4 tsp white pepper.
Protein: 60 g chicken thigh, cut small, or 1 firm tofu slice.
Vegetables: 1/2 corn cup, 3 broccoli florets, 1/4 red onion.
Egg: 1 soft-boiled egg.
Toppings: 1 tbsp toasted sesame, 1 tbsp sliced scallion, 1 nori strip.

Steps:
1. Boil 400 ml water with the broth boost; medium heat, 3 min.
2. Add chicken; simmer 4 min until cooked through.
3. Add noodles; cook 3 min, stirring once.
4. Add corn and broccoli; cook 2 min.
5. Lower heat; stir in miso off the boil, 30 seconds.
6. Poach egg in the broth 3 min on low.
7. Ladle into a bowl; top with sesame, scallion and nori.

Variations:
1. Spicy: add 1 tsp gochugaru with the broth boost.
2. Seafood: swap chicken for 60 g peeled shrimp, 2 min.

Tips:
1. Keep the miso off the boil so it stays creamy.
2. Cook noodles last so they never go soggy.
3. Add vinegar at the end for a bright finish.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
