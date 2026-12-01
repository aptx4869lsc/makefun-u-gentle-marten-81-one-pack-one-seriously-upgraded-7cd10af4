#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Upgrade one single 100 g pack of instant noodles (any chicken or beef flavour).

Broth boost: 15 g white miso paste, 10 g unsalted butter, 1 tsp light soy sauce,
1 tsp rice vinegar, 200 ml hot water.
Protein: 60 g chicken thigh, sliced thin.
Vegetables: 80 g cabbage, shredded; 40 g carrot, julienned; 20 g scallion, sliced.
Egg: 1 large egg.
Toppings: 1 tsp toasted sesame seeds; 1/4 tsp white pepper; 1 tsp chili oil.

Steps:
1. Melt butter in a pan over medium heat; cook chicken 3 minutes until golden.
2. Add cabbage and carrot; stir-fry 2 minutes.
3. Pour in hot water, miso, soy sauce; simmer 3 minutes.
4. Add noodle block; cook 3 minutes, stirring once.
5. Drizzle vinegar over noodles; crack egg on top; cover 2 minutes.
6. Garnish with scallion, sesame, white pepper, chili oil.

Variations: swap chicken for 60 g shrimp; add 30 g mushrooms.
Tips: cook noodles 1 minute less to avoid sogginess; balance salt with vinegar;
serve immediately so noodles stay firm."""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
