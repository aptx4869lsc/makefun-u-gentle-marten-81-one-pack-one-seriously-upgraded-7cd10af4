#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

You start with exactly one pack of instant ramen (about 110 g of dried
noodles with its seasoning packet).  You end with a warm, glossy, deeply
savoury bowl that tastes like it took an hour, not three minutes.  Every
step below uses only a stove, a small saucepan, a bowl and a fork.

Ingredients
------------
- 1 pack instant ramen (any flavour; miso or chicken works best)
- 1 tbsp unsalted butter
- 1 large egg
- 1 tbsp white miso paste
- 1 tsp soy sauce
- 1/2 tsp honey
- 1 scallion, thinly sliced (green part only)
- 1/2 tsp toasted sesame seeds
- 1/4 cup boiling water from the kettle (for the miso slurry)

Method
------
1. Boil the kettle.  Heat the saucepan over medium heat and melt the
   butter.  Let it foam and turn a nutty, light brown colour (about
   90 seconds).  Watch it closely: brown butter is the whole point of
   this bowl.
2. Add the ramen seasoning packet to the brown butter and stir for 30
   seconds until it smells toasty.  Pour in 2 cups of boiling water,
   reduce the heat to medium-low and simmer uncovered for 4 minutes,
   stirring once.
3. Meanwhile, whisk the egg in a small bowl.  In a separate small bowl,
   mix the miso paste with the 1/4 cup of boiling water until smooth.
4. Drop the dried noodles into the simmering broth and cook for 3
   minutes, stirring once, until just tender.  Taste the broth: it
   should be rich and savoury from the brown butter and seasoning.
5. Lower the heat to low.  Drizzle the egg over the surface of the broth
   in a thin stream while stirring gently in one direction.  Let it
   sit for 45 seconds so the egg ribbons into soft curds.
6. Stir in the miso slurry, soy sauce and honey.  Taste and adjust: a
   little more soy for salt, a little more honey for balance.  Do not
   boil again once the miso is in.
7. Ladle the noodles and broth into a warmed bowl.  Scatter the sliced
   scallion and sesame seeds over the top.  Eat immediately, while the
   brown butter aroma is still rising.

Why it works
------------
The brown butter toasts the seasoning packet and gives the broth a
nutty depth that plain water never can.  The egg adds richness and a
silky texture, the miso adds fermented savoury complexity, and the
honey rounds out the salt.  One pack, one seriously upgraded bowl.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
