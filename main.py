#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Base: one single pack of instant noodles (about 100 g dry) with its seasoning
packet.  Everything below is measured for that one pack, nothing else.

Broth boost
- 15 g unsalted butter
- 1 tbsp white miso paste
- 1 tbsp light soy sauce
- 1 tsp toasted sesame oil
- 500 ml water
- 1/2 tsp sugar

Protein
- 2 eggs
- 60 g thin pork slices (or 2 tbsp shredded chicken)

Vegetables
- 100 g fresh spinach (or 60 g frozen)
- 1/4 medium cabbage, about 40 g, sliced thin
- 2 stalks green onion, cut in 3 cm lengths

Egg
- 2 eggs, one soft-poached, one soft-scrambled

Toppings
- 1 tbsp toasted sesame seeds
- 1/2 tsp chilli flakes (or 1/2 tsp gochugaru)
- 1 tsp sliced pickled ginger

Steps
1. Brown the butter.  Put the 15 g butter in a small pan over medium heat.
   Stir 2 minutes until it smells nutty and turns the colour of hazelnuts,
   then pull the pan off the heat.
2. Start the broth.  Add the 500 ml water to the pan with the brown butter,
   scrape the pan, and bring to a boil over high heat, about 3 minutes.
3. Season.  Lower the heat to medium.  Whisk the miso, soy sauce, sesame oil
   and sugar into the broth off the boil so the miso stays smooth, about
   30 seconds.  Taste: it should taste savoury and round, not salty.
4. Cook the cabbage.  Drop the 40 g cabbage into the broth and cook 2 minutes
   at a bare simmer.
5. Cook the noodles.  Add the noodles and the seasoning packet, stir once,
   and cook 3 minutes at a low simmer, stirring every 30 seconds so the
   noodles cook evenly.
6. Add the spinach.  Stir the spinach in for the last 60 seconds; it wilts
   in the residual heat.
7. Poach the first egg.  Crack one egg into a small cup.  Swirl the broth
   gently, slide the egg in, and cook 2 minutes at the barest simmer for a
   runny yolk.
8. Scramble the second egg.  Beat the second egg with 1 tsp water.  Heat a
   small non-stick pan over medium-low with 1 tsp oil, pour the egg in, and
   pull the pan off the heat after 40 seconds; the egg should still be soft.
9. Assemble.  Ladle the noodles and broth into a bowl, lay the pork slices
   on top (pour hot broth over them for 20 seconds if raw), add the
   scrambled egg, then the poached egg.  Scatter the green onion, sesame
   seeds, chilli flakes and pickled ginger.

Variation 1: Spicy sesame.  Swap the miso for 1 tbsp gochujang and add
1 extra tsp sesame oil; keep the brown butter.

Variation 2: Tomato miso.  Add 80 g chopped tomato with the cabbage and
cook 3 minutes; add 1 extra tsp sugar to balance the acid.

Tips
1. Keep the heat low once the noodles go in; a hard boil makes them gummy
   and the broth cloudy.
2. Add the miso off the boil so it stays smooth and does not clump.
3. Cook the spinach for the last minute only; longer turns it dark and
   soggy, and the bowl loses its fresh green bite.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
