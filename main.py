#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Miso Butter Corn Egg Bowl

Base: one single pack of instant noodles (any wheat-noodle pack, about 85 g dry).
Everything below upgrades that one pack; nothing replaces it.

Broth boost (for one bowl):
- 1 tbsp white miso paste (about 18 g)
- 1 tbsp soy sauce (about 15 ml)
- 1 tsp fish sauce (about 5 ml)
- 1 tbsp unsalted butter (about 14 g)
- 1 tsp sugar (about 4 g)
- 1 cup hot water (240 ml) plus the flavour sachet from the pack

Protein:
- 1 large egg
- 40 g thin pork belly or streaky bacon, cut into 1 cm strips

Vegetables:
- 80 g corn kernels (fresh or frozen)
- 60 g firm tofu, cut into 1 cm cubes
- 1 spring onion, sliced
- 1 tsp neutral oil

Toppings:
- 1 tbsp toasted sesame seeds
- 1/2 tsp chilli oil (or 1/4 tsp chilli flakes)
- 1 extra spring onion, finely sliced
- 1 tsp toasted black sesame (optional)

Steps:
1. Heat the oil in a small pan over medium heat. Add the pork strips and cook 3 minutes, stirring, until the edges brown.
2. Add the tofu cubes and cook 2 minutes, turning once, until golden on two sides.
3. Add the corn and 60 ml water. Simmer 2 minutes, then cover and keep warm off the heat.
4. In a separate bowl, whisk the miso, soy sauce, fish sauce, sugar and butter with 60 ml of the hot water until the butter melts. This is the broth boost.
5. Bring 1 cup (240 ml) of water to a boil. Add the flavour sachet and the broth boost mixture, stirring to dissolve the miso. Keep at a bare simmer; do not boil hard after the miso goes in.
6. Add the noodles and cook 3 minutes, stirring once, until just tender.
7. Slide the pork, tofu and corn into the pot. Simmer 1 minute so everything shares the broth.
8. Crack the egg into a small cup, slide it onto the surface of the broth and cook 90 seconds, lid on, until the white is set and the yolk is still soft.
9. Ladle the bowl: noodles first, then the pork, tofu and corn, then the egg. Pour the broth over everything.
10. Finish with spring onion, sesame seeds, chilli oil and the extra spring onion.

Variations:
- Spicy miso: swap the chilli oil for 1 tbsp gochujang whisked into the broth boost, and add 1 tsp rice vinegar at the end for acid.
- Mushroom miso: replace the pork with 60 g sliced shiitake, cooked 4 minutes in the oil until browned, and add 1 tsp dried mushroom powder to the broth boost.

Tips for a rich, balanced, not-soggy bowl:
- Cook the noodles 30 seconds short of the packet time; they finish in the hot broth and stay springy instead of going soft.
- Keep the miso off a rolling boil: high heat after step 5 makes it bitter and dulls the savoury depth.
- Add the egg last and lid the pot for 90 seconds only; a longer lid steams the noodles soggy and overcooks the yolk.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
