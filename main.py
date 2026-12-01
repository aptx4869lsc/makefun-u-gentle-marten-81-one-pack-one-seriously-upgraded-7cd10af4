#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Upgrade one single 100 g pack of instant ramen (about 3 oz, the soup packet
included) with a miso-butter broth, seared chicken, sweet corn, a jammy egg
and crisp shallots. Everything is measured for one pack only.

Broth boost (for one pack):
- 1 tbsp white miso paste (15 g)
- 1 tbsp unsalted butter (14 g)
- 1 tsp light soy sauce (5 ml)
- 1 tsp toasted sesame oil (5 ml)
- 1/2 tsp sugar (2 g)
- 200 ml hot water plus the soup packet

Protein:
- 80 g chicken thigh, cut into 1 cm (1/2 in) cubes
- 1/2 tsp salt and a pinch of white pepper
- 1 tsp neutral oil for the pan

Vegetables:
- 80 g sweet corn, fresh or frozen (about 1/3 cup)
- 40 g baby spinach (about 1 packed cup)
- 1 scallion, sliced thin (about 30 g)

Egg:
- 1 large egg

Toppings:
- 1 tbsp toasted sesame seeds
- 1 tbsp fried shallots or crispy onion bits
- 1/2 tsp chili oil (optional)

Method (one pack, one bowl):
1. Heat a small pan over medium-high heat. Add the 1 tsp oil, then the
   chicken cubes with the 1/2 tsp salt and a pinch of white pepper. Sear
   4 minutes, turning once halfway, until golden and just cooked through.
   Set aside on a clean plate.
2. In the same pan over medium heat, add the corn with 1 tbsp water and cook
   2 minutes, stirring, until the kernels are hot and lightly browned.
3. Put the soup packet in a 500 ml bowl. Add the 200 ml hot water, the miso,
   butter, soy sauce, sesame oil and sugar. Stir until the miso and butter
   dissolve; do not boil the miso.
4. Cover the bowl and microwave 2 minutes at high power, or set aside while
   you finish the egg.
5. Fry the egg in the pan over medium heat, 2 minutes for a jammy yolk or
   3 minutes for a set yolk. Slide it over the broth.
6. Add the noodles, cover and cook 3 minutes (stovetop: 2 minutes in a
   rolling boil, then off the heat under a lid). Drain any extra water.
7. Scatter the spinach over the hot noodles, cover 30 seconds, then stir
   until just wilted. Top with the chicken, corn, scallion, sesame seeds,
   fried shallots and chili oil.

Two variations:
- Miso butter shrimp bowl: swap the chicken for 100 g peeled shrimp; sear
  90 seconds per side and add at the end so it stays springy.
- Smoky miso corn bowl: add 1/2 tsp smoked paprika to the broth and use
  1/2 tsp chili crisp instead of chili oil for a deeper, warmer bowl.

Three tips:
- Keep the broth rich but balanced: whisk the miso into the hot water off
  the heat so it stays smooth, and taste before adding the soy sauce.
- Keep the noodles from going soggy: cook them just under the packet time,
  drain well, and stir them into the broth only in the last 30 seconds.
- Build the bowl in layers: chicken and corn first, noodles next, egg and
  greens last, so every bite has crisp, soft and jammy in one spoonful.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
