#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one 100 g pack of plain instant ramen noodles (the kind with the
flavour sachet still sealed).  Everything below is measured for that one
pack and a 600 ml steel pot.

Broth boost
- 1 tbsp white miso paste (15 g), whisked smooth
- 1 tbsp light soy sauce (15 ml)
- 1 tsp toasted sesame oil (5 ml)
- 1 tsp rice vinegar (5 ml)
- 1/2 tsp sugar (2 g)
- 1/4 tsp white pepper (1 g)
- 1 tbsp butter (14 g), cut in two

Protein
- 1 egg (50 g)
- 60 g firm tofu, patted dry and cut in 1 cm cubes

Vegetables
- 1/2 sweetcorn (75 g), kernels cut off the cob
- 1/4 red bell pepper (50 g), cut in 5 mm strips
- 2 spring onions (40 g), whites and greens kept apart

Toppings
- 1/2 tsp toasted sesame seeds (2 g)
- 1/4 tsp nori strips (1 g)
- 1 tsp chilli oil (5 ml), optional

Method
1. Whisk the miso, soy sauce, sesame oil, vinegar, sugar and white pepper
   in a small bowl until no lumps remain; set aside.
2. Put 600 ml water in the pot over high heat and bring to a rolling boil,
   about 4 minutes.
3. Lower the heat to medium and add the miso mixture and half the butter.
   Stir for 30 seconds so the miso never boils; a rolling boil makes it
   taste flat.
4. Add the tofu cubes and the pepper strips.  Simmer at medium heat for
   3 minutes, stirring once.
5. Add the sweetcorn and the noodle cake.  Cook at medium heat for 3
   minutes, lifting the noodles with chopsticks so they separate.
6. Beat the egg in a cup.  With the pot still at medium heat, pour the egg
   in a thin stream while stirring the noodles in one direction for 20
   seconds; stop the moment the egg turns soft and silky, not set.
7. Take the pot off the heat.  Stir in the remaining butter and the
   spring onion whites.  Taste: add a splash of vinegar or a pinch of
   sugar only if it needs it.
8. Pour into a bowl.  Scatter the spring onion greens, sesame seeds,
   nori strips and chilli oil over the top.

Variations
- Spicy peanut bowl: swap the miso for 1 tbsp peanut butter and add
  1/2 tsp gochugaru with the pepper.
- Seafood bowl: add 40 g peeled shrimp in step 4 and 1/2 tsp
  dashi powder to the broth in step 3.

Tips
- Keep the miso off the boil: whisk it into the broth off the heat and
  warm it gently, or the flavour goes flat and the soup turns chalky.
- Cook the egg last and off the boil, so the strands stay silky and the
  broth stays clear instead of cloudy.
- Lift the noodles with chopsticks while they cook, so they never sit
  in the broth and go soft and soggy; serve at once.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
