#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Upgrade one single pack of instant noodles (about 100 g dried noodles, one
flavour sachet) into a rich, balanced bowl that still tastes of itself.

Broth boost
- 15 g white miso paste
- 10 g unsalted butter
- 1 tsp light soy sauce
- 1 tsp toasted sesame oil
- 300 ml hot water (from a full kettle)

Protein
- 1 large egg
- 40 g shredded chicken breast (or 40 g firm tofu)

Vegetables
- 60 g baby spinach
- 40 g shredded carrot
- 30 g sliced scallion (white and green parts kept separate)

Toppings
- 1 tsp toasted sesame seeds
- 1 tsp sliced chilli (optional)
- 1 tsp crispy shallots (optional)

Method
1. Heat a medium saucepan over medium heat. Add the butter and let it melt,
   then cook 1-2 minutes until it smells nutty and turns light brown.
2. Add the carrot and cook 2 minutes, stirring, until just softened.
3. Pour in 300 ml hot water, add the miso paste and whisk until dissolved.
   Do not boil hard once the miso is in; keep it at a bare simmer.
4. Add the flavour sachet from the noodle pack and stir. Simmer 1 minute.
5. Add the noodles and cook exactly as the pack says (usually 3 minutes),
   stirring once halfway. Keep the heat at a bare simmer.
6. In the last 30 seconds add the spinach so it wilts but stays bright.
7. Crack the egg into a small cup. Lower the heat to low. Stir the broth once,
   then slide the egg in. Poach 2 minutes covered, until the white is set
   and the yolk is still soft.
8. Turn off the heat. Add the soy sauce and sesame oil. Stir once.
9. Ladle the noodles and broth into a bowl. Lay the poached egg on top.
10. Scatter the scallion greens, sesame seeds, chilli and crispy shallots.

Variations
- Spicy peanut bowl: swap the miso for 15 g peanut butter and 1 tsp gochujang;
  add 1 tsp rice vinegar at the end for acid.
- Seafood bowl: replace the egg with 60 g peeled shrimp; poach the shrimp in
  the broth for 90 seconds in step 7, then add a squeeze of lime.

Tips
- Keep the miso off the boil: once it is in, hold a bare simmer so the broth
  stays smooth and savoury rather than bitter.
- Cook the noodles in the flavoured broth, not plain water, so the upgrade
  layers on the pack's own taste instead of masking it.
- Drain the noodles for 5 seconds before the final bowl and add them back
  just before serving, so they stay springy and never go soggy.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
