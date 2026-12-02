#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

A single pack of instant noodles, upgraded into a restaurant-style bowl with
five additions: brown butter, white miso, a jammy egg, garlic oil, and scallions.
Everything fits one pack of noodles, one bowl, and ten minutes.

Ingredients
------------
- 1 pack instant noodles (any wheat-based variety)
- 1 tbsp unsalted butter
- 1 tbsp white miso paste
- 1 egg
- 2 cloves garlic, thinly sliced
- 2 tbsp neutral oil
- 2 scallions, sliced
- 1 cup hot water
- Pinch of white pepper

Method
-------
1. Brown the butter: melt 1 tbsp butter in a small pan over medium heat.
   Stir until it foams, smells nutty, and turns amber, about 2 minutes.
   Remove from heat.
2. Make the garlic oil: warm 2 tbsp neutral oil in the same pan over low heat.
   Add the sliced garlic and cook until pale gold, about 1 minute.
   Remove from heat.
3. Build the broth: pour 1 cup hot water into the serving bowl. Whisk in
   1 tbsp white miso until dissolved. Add the brown butter and a pinch
   of white pepper. Stir.
4. Cook the noodles: add the noodle block to the bowl. Microwave or cover
   and let sit 3 minutes, then stir. Cook 2 more minutes until tender.
5. Add the egg: crack the egg into the bowl. Cover and let sit 90 seconds
   for jammy whites and a runny yolk.
6. Finish: drizzle the garlic oil over the top. Scatter sliced scallions.

Result
------
A single pack of instant noodles becomes a brown butter miso egg bowl:
savory, nutty, and rich, with a jammy egg and crisp garlic oil.
"""

def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
