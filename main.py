#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Base: one single pack of instant ramen (about 85 g noodles, 3 g soup base).
Everything below upgrades that one pack; nothing is doubled and nothing
is skipped.

Broth boost (exact amounts):
- 1 tbsp white miso paste (18 g)
- 1 tbsp soy sauce (15 ml)
- 1 tsp toasted sesame oil (5 ml)
- 15 g butter, cut into 4 small pieces
- 1 cup hot water (240 ml) for the soup base

Protein:
- 1 large egg (about 55 g)
- 60 g firm tofu, drained and patted dry
- 1 tsp neutral oil (5 ml)

Vegetables:
- 80 g corn kernels, fresh or frozen (about 1/2 cup)
- 40 g sliced scallions (about 2 stalks)
- 20 g shredded nori (about 1 sheet)

Toppings:
- 1 scallion stalk, finely sliced
- 1/2 tsp toasted sesame seeds
- 1/4 tsp shichimi togarashi

Step by step cooking with times and heat:
1. Heat a small nonstick pan over medium heat (about 6/10). Add the 1 tsp
   neutral oil. Add the 60 g tofu in one layer. Cook 4 minutes, turning once
   at 2 minutes, until golden on both sides. Remove and set aside.
2. In the same pan over medium heat, add the 80 g corn. Cook 2 minutes,
   stirring, until the corn is hot and lightly toasted.
3. Bring 1 cup (240 ml) hot water to a boil over high heat (about 9/10).
   Add the soup base from the pack and the 1 tbsp miso paste. Whisk the
   miso into the broth off the heat so it dissolves; do not boil hard after
   adding it. Add the 1 tbsp soy sauce and 1 tsp toasted sesame oil.
4. Add the noodles. Cook 3 minutes over medium heat (about 6/10), stirring
   once at 1 minute and again at 2 minutes, until the noodles are tender but
   still firm.
5. Lower the heat to low (about 2/10). Add the 15 g butter in 4 pieces,
   stirring until each piece melts. Stir in the toasted corn and the tofu.
6. Taste the broth. If it tastes flat, add 1/2 tsp soy sauce (about 2.5 ml)
   more. If it is too salty, add 1 tbsp hot water (15 ml).
7. Poach the egg: in a small pan of water at a bare simmer (about 3/10),
   crack the egg in. Cook 3 minutes for a soft set with a runny yolk.
   Lift out with a slotted spoon.
8. Ladle the noodles and broth into a bowl. Top with the tofu, corn, the
   poached egg, sliced scallion, shredded nori, sesame seeds and shichimi.

Two variation ideas:
- Spicy gochujang bowl: swap the miso for 1 tbsp gochujang (18 g) and add
  1/2 tsp gochugaru (1 g) with the corn. Keep the butter and egg the same.
- Greens bowl: swap the corn for 80 g baby spinach and add 20 g sliced
  shiitake. Cook the greens in the last 30 seconds so they stay bright.

Three tips for a rich, balanced bowl that does not go soggy:
- Keep the noodles separate from the broth until the last second: cook them
  in the broth only for the final 30 seconds, so they stay springy.
- Balance richness with acid: a few drops of rice vinegar (about 1 tsp)
  brightens the butter and miso without more salt.
- Do not soak the egg: poach it just before serving and set it on top of
  the hot broth for no more than 1 minute, so the yolk stays runny.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
