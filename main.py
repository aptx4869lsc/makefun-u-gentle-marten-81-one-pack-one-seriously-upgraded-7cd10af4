#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one single 100 g pack of instant ramen (about 110 g dry noodles) with
a clear broth, a soft egg, sweet corn, savoury pork and a buttery finish.

Broth boost (for one pack):
- 1 tbsp white miso paste (about 15 g)
- 1 tsp light soy sauce (5 ml)
- 1 tsp toasted sesame oil (5 ml)
- 10 g unsalted butter, cut small
- 1/2 tsp sugar (2 g)
- 1/4 tsp white pepper (0.5 g)

Protein:
- 60 g thin pork slices (or chicken thigh strips)
- 1/2 tsp soy sauce (2.5 ml)
- 1/4 tsp cornstarch (1 g)
- 1/2 tsp neutral oil (2.5 ml)

Vegetables:
- 80 g corn kernels (fresh or frozen)
- 60 g napa cabbage, cut into 2 cm pieces
- 1 small garlic clove, finely chopped
- 1 tbsp water (15 ml)

Egg:
- 1 large egg
- 1 tsp water (5 ml)

Toppings:
- 1 scallion, sliced thin
- 1/2 tsp toasted sesame seeds
- 1/2 tsp chilli oil (optional)

Cook:
1. Mix the pork with soy sauce and cornstarch; set aside 5 minutes.
2. Heat a small pan on medium-high. Add the neutral oil, then the pork in one layer. Cook 2 minutes, flip, cook 1 minute more. Remove.
3. In the same pan, add garlic and cabbage with the water. Cook on medium 3 minutes, stirring, until the cabbage is just tender.
4. Add the corn and cook 1 minute.
5. Pour 400 ml water into a pot. Bring to a boil on high, about 4 minutes.
6. Add the noodle block and the flavour packet. Boil on medium-high 3 minutes, stirring once.
7. Lower the heat to medium-low. Add the miso paste and stir it into the broth for 30 seconds; do not boil after adding it.
8. Add the butter, soy sauce, sesame oil, sugar and white pepper. Stir 30 seconds until the butter melts.
9. Add the cabbage, corn and pork back to the pot. Warm through 1 minute.
10. Beat the egg with the water. Lower the heat to low, pour the egg over the noodles and let it sit 45 seconds without stirring. Lift the noodles once to make a nest, then cover 30 seconds more until the egg is just set.
11. Pour into a bowl. Top with scallion, sesame seeds and chilli oil.

Variations:
- Spicy miso: add 1/2 tsp gochugaru with the miso and 1/2 tsp extra chilli oil on top.
- Mushroom upgrade: replace the pork with 80 g sliced shiitake and add 1/2 tsp mushroom powder to the broth.

Tips:
- Keep the miso off the boil: stir it in after the heat drops so the broth stays clean and savoury.
- Cook the egg last and off the boil so the white is soft and the yolk stays creamy.
- Add the vegetables just before serving so the noodles stay springy and the bowl never goes soggy.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
