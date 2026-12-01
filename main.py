#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded recipe for a single pack of instant noodles
to /output/entry.txt.  Deterministic: no randomness, no clock, no network.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

RECIPE = """One Pack, One Seriously Upgraded Bowl: Brown Butter Miso Egg Bowl

Base: one 100 g pack of plain or chicken instant noodles, any supermarket brand.

Broth boost: 1 tbsp white miso paste, 1 tsp light soy sauce, 1 tsp toasted sesame oil, 1 tsp honey, 200 ml hot water plus the noodle flavour packet.
Protein: 100 g minced pork or 2 thin chicken cutlets.
Vegetables: 100 g shredded napa cabbage, 50 g fresh bean sprouts, 1 scallion.
Egg: 1 egg, 1 tsp rice vinegar.
Toppings: 1 tbsp crispy shallots, 1 tsp black sesame seeds, 1 tsp chilli crisp.

Cook:
1. Heat 1 tsp neutral oil in a small pan over medium heat. Add the minced pork with a pinch of salt; stir 3 minutes until just browned. Set aside.
2. Pour 200 ml hot water into the bowl. Add the miso, soy sauce, sesame oil and honey; whisk until smooth. Add the flavour packet.
3. Add the cabbage and bean sprouts. Microwave or cover and cook 2 minutes on high until just wilted.
4. Add the noodles. Cook 3 minutes, stirring once, until tender but firm.
5. Stir the egg into the broth in a thin stream while stirring the noodles; cook 30 seconds until softly set.
6. Top with the pork, scallion, crispy shallots, sesame seeds and chilli crisp.

Variations:
- Swap the pork for 100 g peeled shrimp; cook 2 minutes.
- Add 1 tbsp tahini to the broth for a nutty, creamy bowl.

Tips:
- Whisk the miso into the broth before the noodles so it never clumps.
- Keep the egg stirred in at the end so the noodles stay springy, not soggy.
- Add the vegetables only for the last 2 minutes so they stay crisp and bright.
"""


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
