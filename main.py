#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Upgrade one 85 g pack of plain instant ramen noodles (the flavour sachet kept aside).

Broth boost: 15 g white miso paste, 10 g butter, 1 tbsp light soy sauce,
1 tsp toasted sesame oil, 150 ml hot water from the kettle.
Protein: 60 g chicken thigh, cut small.
Vegetables: 80 g cabbage, 40 g carrot, 20 g scallion.
Egg: 1 egg.
Toppings: 1 tbsp toasted sesame seeds, 1 sliced scallion.

1. Melt the butter in the pot over medium heat until it smells nutty, 2 minutes.
2. Add the chicken; cook 4 minutes, stirring, until pale and firm.
3. Add the cabbage and carrot; cook 3 minutes, stirring often.
4. Pour in 400 ml hot water and the broth boost; whisk the miso smooth first.
5. Add the noodles; cook 3 minutes over medium heat, stirring once.
6. Lower the heat; crack in the egg; cook 2 minutes for a soft set.
7. Turn off; rest 1 minute; scatter sesame and scallion.

Variation 1: swap the chicken for 60 g firm tofu and add 1 tsp gochujang.
Variation 2: add 1 tsp white pepper and 40 g baby spinach at step 5.

Tips: keep the heat medium so the miso never boils; salt the broth at the end;
serve at once so the noodles stay springy, not soggy."""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
