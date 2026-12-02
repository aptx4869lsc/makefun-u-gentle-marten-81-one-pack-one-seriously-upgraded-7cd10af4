#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

You start with one pack of instant ramen (about 85 g of noodles, one soup
packet, one oil or seasoning packet).  You end with a bowl that tastes like
it took an hour, not three minutes.  Everything below is done with a home
stove, one pan, one pot, and one bowl.

Ingredients
------------
- 1 pack instant ramen (any brand; a straight noodle works best)
- 1 egg
- 1 tbsp butter
- 1 tbsp white miso paste
- 1 tsp soy sauce
- 1 tsp rice vinegar
- 1/2 tsp sugar
- 1 scallion, sliced thin
- 1 tbsp toasted sesame seeds (or 1/2 tsp sesame oil)
- 1/2 cup frozen peas (optional)
- 1 cup water plus 1 cup broth (or just 2 cups water)
- 1/2 tsp chili flakes or chili crisp (optional)

Steps
-----
1. Boil 2 cups of water in a pot.  When it boils, add the soup packet and
   stir until dissolved.  Keep at a bare simmer.
2. In a small pan, melt the butter over medium heat.  Swirl the pan until
   the butter foams, then turns golden brown and smells nutty (about 2
   minutes).  Pull it off the heat right when it browns; it keeps cooking
   from residual heat.
3. Crack the egg into the pan and let it set for 30 seconds, then baste it
   with the brown butter until the white is set and the yolk is still
   soft.  Slide it onto a plate.
4. Add the noodles to the simmering broth.  Cook 3 minutes, stirring
   once, then add the peas for the last minute.
5. Turn off the heat.  Ladle the hot broth over the noodles in a bowl.
   Do not pour the whole packet of oil in; use half and save the rest.
6. In a small cup, whisk the miso, soy sauce, vinegar, and sugar with a
   spoonful of the hot broth until smooth.  Pour this over the noodles.
7. Slice the egg and lay it on top.  Scatter the scallion and sesame
   seeds.  Add a pinch of chili flakes or a drizzle of chili crisp.
8. Eat immediately, while the yolk is still soft.

Why it works
-----------
Brown butter adds a nutty depth that the packet alone cannot give.  Miso
adds umami without making the soup salty.  A soft egg adds richness and
a silky texture.  The vinegar and sugar balance the salt.  Everything is
cooked in one pot and one pan, so cleanup is one bowl.

Time: 15 minutes.  Serves: 1.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
