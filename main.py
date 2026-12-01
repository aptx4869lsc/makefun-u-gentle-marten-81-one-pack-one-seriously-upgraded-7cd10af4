#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Upgrade one single 100 g pack of instant ramen (chicken or beef flavour). Every amount below is for that one pack and one bowl.

Broth boost: 15 g white miso paste, 10 g unsalted butter, 1 tsp light soy sauce, 1 tsp toasted sesame oil, 1 tsp honey, 200 ml water plus the 150 ml the flavour packet asks for.
Protein: 60 g chicken thigh, cut into 1 cm cubes, or 1 firm tofu steak 1 cm thick.
Vegetables: 60 g cabbage, finely shredded; 30 g carrot, cut into thin coins; 15 g fresh spinach; 1 spring onion, sliced.
Egg: 1 soft-boiled egg, 6 minutes from boiling.
Toppings: 1 tsp toasted black sesame seeds; 1 tsp crumbled nori; 1 tsp pickled ginger; 1 extra tsp butter.

Method:
1. Heat a dry pan over medium heat. Add the chicken cubes in one layer; cook 4 minutes without moving, then flip and cook 3 minutes more until golden. Season with a pinch of salt. Remove and set aside. Heat: medium, no lid.
2. In the same pan, melt the 10 g butter over medium-low heat. Add the carrot coins and cabbage; stir 2 minutes until the edges soften but the centres stay crisp. Heat: medium-low.
3. Add the 200 ml water, the flavour packet and the miso paste. Whisk the miso into the warm broth off the heat so it stays smooth; never boil it. Heat: medium, 3 minutes.
4. Add the noodles. Heat: medium-high, 3 minutes, stirring once halfway. The noodles should still have a firm bite.
5. Stir in the light soy sauce, sesame oil and honey. Heat: low, 30 seconds.
6. Drop the spinach in for the last 30 seconds, just to wilt. Heat: low.
7. Pour the broth and noodles into the bowl. Nestle the chicken on top. Halve the 6-minute egg and lay it beside the noodles. Scatter the spring onion, sesame seeds, nori and pickled ginger. Finish with the extra teaspoon of butter melting over everything.

Variation 1 - Spicy Gochujang Bowl: swap the miso for 12 g gochujang and add 5 g gochugaru; keep the brown butter and the 6-minute egg.
Variation 2 - Mushroom Umami Bowl: swap the chicken for 80 g sliced shiitake and 30 g enoki; add 1 tsp mushroom powder to the broth.

Tips:
1. Cook the noodles 30 seconds short of the packet time; they finish in the hot broth and stay springy instead of going soggy.
2. Whisk the miso into the broth off the heat; boiling miso turns bitter and dulls the savoury depth.
3. Keep the cabbage and carrot crisp by cooking them 2 minutes only; they carry the freshness that balances the rich broth.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
