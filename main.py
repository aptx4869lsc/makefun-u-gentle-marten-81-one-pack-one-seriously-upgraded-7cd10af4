#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one single pack of instant noodles (about 85 g of noodles) into a
restaurant-style bowl with a deep savoury broth, a silky egg, sweet corn
and a buttery finish.  Every amount is measured for one pack only.

Broth boost (for one pack)
- 1 tbsp white miso paste (about 18 g)
- 1 tbsp light soy sauce (about 15 ml)
- 1 tbsp toasted sesame oil (about 14 ml)
- 1 tbsp unsalted butter (about 14 g)
- 1 tsp sugar (about 4 g)
- 1 cup hot water (240 ml) plus the flavour sachet from the pack

Protein
- 1 large egg
- 60 g cooked shredded chicken (or 1 small can of tuna, drained)

Vegetables
- 80 g sweetcorn kernels (fresh, frozen and thawed, or canned)
- 40 g firm tofu, cut into 1 cm cubes
- 20 g sliced spring onion

Toppings
- 1 tbsp toasted sesame seeds
- 1 tbsp chopped fresh coriander (optional)
- 1 extra tsp miso paste for the finishing swirl

Step by step cooking
1. Heat 1 tbsp of the butter in a small pan over medium heat.  Add the
   tofu cubes and cook 3 minutes, turning once, until golden on two sides.
   Remove and set aside.
2. Pour the 240 ml of hot water into the noodle bowl.  Add the flavour
   sachet from the pack and stir until it dissolves.  Keep the water at a
   bare simmer; do not let it boil hard.
3. Whisk the egg with 1 tsp of water in a small bowl.  Heat a non-stick
   pan over medium-low heat with a drop of oil.  Pour in the egg and cook
   90 seconds, lifting the edges with a spatula, until just set but still
   glossy.  Slide it onto a plate and slice into strips.
4. Add the sweetcorn and the cooked chicken to the broth.  Simmer 2
   minutes so the corn turns hot and the broth takes on a light sweetness.
5. Add the noodles and cook 3 minutes at a bare simmer, stirring once or
   twice, until the noodles are just tender and still springy.
6. Turn off the heat.  Whisk the 1 tbsp of miso, the light soy sauce, the
   sesame oil and the sugar into 2 tbsp of the hot broth in a small cup,
   then stir that mixture back into the bowl.  Add the remaining 1 tbsp of
   butter and stir until it melts.  Never boil the miso; it turns bitter.
7. Ladle the noodles and broth into the serving bowl.  Top with the egg
   strips, the golden tofu, the spring onion, the sesame seeds and the
   coriander.  Serve at once.

Two variation ideas
- Spicy gochujang bowl: swap the miso for 1 tbsp gochujang paste and add
  1 tsp rice vinegar and 1 thin slice of fresh ginger to the broth.
- Tomato egg bowl: add 80 g of chopped ripe tomato with the corn and cook
  3 minutes until it breaks down, then finish with the miso butter as
  written and a little extra vinegar.

Three tips for a rich, balanced, not soggy bowl
- Cook the noodles in the broth for only 3 minutes and lift them out a
  little early; they finish in the hot bowl and stay springy instead of
  going soft.
- Dissolve the miso off the heat in a spoonful of broth first; boiling it
  kills the flavour and makes the broth cloudy.
- Keep the butter for the last stir, off the heat, so the broth turns
  glossy and rich without turning greasy or breaking.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
