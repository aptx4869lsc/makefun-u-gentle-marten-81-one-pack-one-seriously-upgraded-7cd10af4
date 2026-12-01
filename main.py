#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one single pack of instant noodles (about 100 g dry) into a rich,
balanced bowl that still tastes of itself.

Broth boost
- 1 tbsp white miso paste (about 18 g)
- 1 tbsp soy sauce (15 ml)
- 1 tbsp rice vinegar (15 ml)
- 1 tsp sugar (4 g)
- 1 tsp sesame oil (5 ml)
- 30 g butter, cut into small pieces

Protein
- 60 g chicken thigh, cut into 1 cm cubes
- 1/2 tsp salt
- 1/4 tsp white pepper

Vegetables
- 80 g corn kernels (fresh or frozen)
- 60 g cabbage, shredded fine
- 30 g scallion, sliced thin
- 10 g ginger, minced

Egg
- 1 large egg

Toppings
- 1 tbsp toasted sesame seeds
- 1 tbsp sliced nori
- 1 tbsp chili crisp (optional)

Cooking steps
1. Heat a small pan over medium heat. Add 1 tsp oil, then the chicken. Season with salt and pepper. Cook 4 minutes, stirring, until golden and cooked through. Set aside.
2. In the same pan, add the ginger and corn. Cook 2 minutes over medium heat until the corn is hot and slightly browned.
3. Add 400 ml water, the miso, soy sauce, rice vinegar, sugar and sesame oil. Stir the miso in slowly so it does not clump. Bring to a boil over high heat, then lower to medium and simmer 3 minutes.
4. Add the dry noodle block and the flavour sachet from the pack. Cook 3 minutes, stirring once, until the noodles are soft but still springy.
5. Add the cabbage and cook 1 minute. Add the butter and stir until it melts into the broth.
6. Lower the heat to medium-low. Make a small well in the noodles, crack in the egg, and cook 2 minutes with the lid on, until the white is set and the yolk is still soft.
7. Return the chicken to the pan. Ladle into a bowl. Top with scallion, sesame, nori and chili crisp.

Variation 1: Swap the chicken for 60 g firm tofu, cubed, and add 1 tsp smoked paprika with the soy sauce.
Variation 2: Use 60 g shrimp instead of chicken, add 1 tsp gochugaru, and finish with a squeeze of lime.

Tips
1. Keep the heat medium once the noodles go in; high heat makes the broth greasy and the noodles stick.
2. Add the miso off the boil and stir it in slowly so the broth stays smooth and the flavour does not turn bitter.
3. Cook the egg last with the lid on, and eat at once; a covered bowl keeps the noodles from going soggy."""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
