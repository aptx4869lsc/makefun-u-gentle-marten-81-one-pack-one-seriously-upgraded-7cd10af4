#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one single 100 g pack of instant ramen (the flavour sachet included).
Everything here is measured for that one pack, nothing else.

Broth boost
- 1 tbsp white miso paste (about 18 g)
- 1 tsp light soy sauce (5 ml)
- 1 tsp toasted sesame oil (5 ml)
- 10 g unsalted butter
- 300 ml water plus 100 ml hot water from a second small kettle

Protein
- 60 g firm tofu, pressed and cut into 1 cm cubes
- 1 tsp neutral oil (5 ml)

Vegetables
- 60 g corn kernels (fresh or frozen, straight from the freezer)
- 40 g Shanghai bok choy, leaves and stems separated
- 1 tbsp pickled ginger (10 g), drained

Egg
- 1 large egg, cold from the fridge

Toppings
- 1 tbsp toasted sesame seeds (6 g)
- 1 spring onion, sliced thin (15 g)
- 1 nori sheet, torn into 4 pieces
- 1 extra pinch of the ramen flavour sachet, saved back

Method
1. Heat the 10 g butter and 1 tsp neutral oil in a medium pot over medium heat until foaming, about 60 seconds.
2. Add the tofu cubes and fry undisturbed 2 minutes until golden underneath, then turn and fry 1 minute more. Season with a pinch of the sachet. Remove to a plate.
3. Pour in the 300 ml water and scrape the pot. Add the miso paste and stir until dissolved, 30 seconds; do not boil after this point.
4. Add the corn and the bok choy stems. Bring to a bare simmer over medium heat, 3 minutes.
5. Add the noodles and cook 3 minutes, stirring once halfway.
6. Add the bok choy leaves and the drained pickled ginger; simmer 1 minute.
7. Turn the heat to low. Stir the soy sauce, sesame oil and the saved pinch of sachet into the broth.
8. Crack the egg into a small cup, slide it into the centre of the pot, cover and poach 3 minutes: white set, yolk still soft.
9. Ladle the noodles and broth into a deep bowl, lay the tofu over, spoon the corn and greens around, then the egg.
10. Scatter sesame seeds, spring onion and nori over the top. Eat at once.

Variation 1: Chili Crisp Tofu Bowl
Swap the miso for 1 tbsp chilli crisp oil (15 g) plus 1 tsp black vinegar (5 ml). Fry the tofu in the chilli crisp itself, keep the egg, and finish with the same sesame and nori.

Variation 2: Tomato Egg Bowl
Replace the miso and soy with 1 tbsp tomato paste (15 g) and 1 tsp sugar (4 g). Simmer the paste in the butter for 60 seconds before adding water, add the corn with the noodles, and keep the poached egg.

Tips
1. Keep the miso off the boil: once it is in, hold the heat at a bare simmer so the broth stays clean and savoury instead of chalky.
2. Cook the noodles in the broth, not in plain water, so the noodles taste of themselves and the bowl stays rich without extra salt.
3. Add the corn and greens only in the last 4 minutes and drain the pickled ginger well, so nothing sits in the hot liquid and goes soggy.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
