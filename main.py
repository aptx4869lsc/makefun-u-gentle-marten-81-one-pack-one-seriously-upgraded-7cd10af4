#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

You start with exactly one pack of instant ramen (about 85 g of noodles and
one flavor packet).  Everything else in this recipe is a single, deliberate
upgrade: brown the butter, build a real broth, and crown the bowl with a
soft egg.  The result is a restaurant-quality bowl from one pack.

Ingredients (one pack serves one):
  - 1 pack instant ramen (noodles + flavor packet)
  - 20 g unsalted butter
  - 1 large egg
  - 1 tbsp white miso paste
  - 1/2 cup water
  - 1 scallion, sliced thin
  - 1/4 tsp freshly ground black pepper
  - pinch of salt

Method:
  1. Melt the butter in a small saucepan over medium heat.  Swirl it until
     the milk solids turn golden brown and it smells nutty, about 3 minutes.
     Watch closely: brown, not black.
  2. Pour in the water and the flavor packet from the ramen.  Whisk in the
     miso paste until it dissolves.  Bring to a gentle simmer.
  3. Lower the heat, crack in the egg, and cover.  Poach it gently for 4
     minutes so the white is set and the yolk is still runny.
  4. Add the noodles and cook for 3 minutes, stirring once, until tender.
  5. Ladle the broth and noodles into a warm bowl.  Slide the egg on top.
  6. Finish with the scallion, black pepper, and a pinch of salt.

Serve immediately, while the butter is still fragrant.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
