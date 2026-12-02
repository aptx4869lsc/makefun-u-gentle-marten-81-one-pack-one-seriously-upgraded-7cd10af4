#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

You start with exactly one pack of instant ramen (about 110 g of dried
noodles plus the seasoning packet).  Everything below is optional except
water, a pan and a bowl.  The upgrade turns a one-packet soup into a
balanced bowl: fat, umami, acid, fresh heat and a soft egg.

Ingredients (one pack)
- 1 pack instant ramen, seasoning packet reserved
- 400 ml water (plus 100 ml more for the sauce)
- 1 tbsp unsalted butter
- 1 tbsp white miso paste
- 1 egg
- 1/2 tsp soy sauce
- 1 tsp rice vinegar
- 1 scallion, thinly sliced
- 1/2 tsp chili oil (or to taste)
- 1/2 tsp toasted sesame seeds

Method
1. Boil the 400 ml water.  Add the noodles and cook 3 minutes less than
   the packet says, so they stay springy.  Lift the noodles out with chopsticks
   or a fork and set them aside; keep the broth in the pan.
2. In a small pan over medium heat, melt the butter and cook it until it
   smells nutty and turns light brown, about 2 minutes.  Pull it off the heat.
3. Whisk the miso into the warm butter, then add the soy sauce, rice vinegar
   and chili oil.  Do not boil miso; it turns grainy.
4. Slide the noodles into the pan, toss so every strand is coated, and cook
   30 seconds more.
5. Poach or soft-boil the egg: 6 minutes from boiling water gives a jammy
   yolk.  Peel it and halve it.
6. Ladle the noodles into a deep bowl, pour the brown butter miso sauce over
   them, add the reserved broth to your taste, then top with the egg halves,
   scallion and sesame seeds.

Why it works
- Brown butter adds a nutty fat that the plain packet lacks.
- Miso and soy sauce deepen the umami without adding salt by volume.
- Rice vinegar and chili oil give the acid and heat that cut the richness.
- A jammy egg adds protein and a creamy yolk that binds the sauce.
- Fresh scallion and sesame give a fresh finish and a little crunch.

Timing: about 12 minutes from empty bowl to table.

Variations
- Vegetarian: skip the egg and add 100 g silken tofu, cubed.
- Spicier: add 1 tsp gochujang to the sauce.
- Creamier: stir 1 tbsp cream cheese into the sauce off the heat.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
