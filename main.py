"""Smoky Golden Fried Rice — a complete fried rice recipe entry for make.fun.

One recipe, written from a plain bowl of cooked rice into something worth
cooking: exact sauce, protein, vegetable, egg and aromatic amounts, timed
steps with heat levels, two variations, and three tips that keep the
grains separate, smoky and never soggy.
"""

import os
from pathlib import Path

RECIPE = """SMOKY GOLDEN FRIED RICE

Sauce: 2 tbsp soy, 1 tbsp oyster, 1 tsp dark soy, 1 tsp sesame oil, 1/2 tsp sugar.
Protein: 150g diced chicken thigh (or shrimp).
Veg: 100g peas and carrots, 3 spring onions.
Egg: 2 eggs, beaten, pinch of salt.
Aromatics: 3 garlic cloves, minced; 1 tbsp grated ginger.

Heat wok on high 2 min until smoking. Fry chicken in 1 tbsp oil, 3 min, golden; set aside. Fry garlic and ginger in 1 tbsp oil 30 sec, add veg 1 min. Push aside, scramble egg 45 sec. Add 400g cold day-old rice; press and toss 2 min on high. Pour sauce around the edge, toss 2 min until grains glisten. Return chicken and spring onions, toss 30 sec. Serve hot.

Variations: (1) Swap chicken for 150g diced spam, top with a fried egg. (2) Stir in 1 tsp chilli crisp and a squeeze of lime.

Tips: (1) Cold day-old rice only - fresh rice steams and clumps. (2) Keep the wok ripping hot; cook in batches so grains fry, not steam. (3) Sauce around the edge, never on the rice, for dry grains and wok hei."""

MAX_CHARS = 1000

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the recipe to entry.txt for the sealed scorer."""
    if not RECIPE.strip():
        raise ValueError("RECIPE must not be empty")
    if len(RECIPE) > MAX_CHARS:
        raise ValueError(
            f"RECIPE must be at most {MAX_CHARS} characters, got {len(RECIPE)}"
        )
    required = ("Sauce:", "Protein:", "Veg:", "Egg:", "Aromatics:",
                "Variations:", "Tips:")
    missing = [part for part in required if part not in RECIPE]
    if missing:
        raise ValueError(f"RECIPE is missing required parts: {missing}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote recipe ({len(RECIPE)} characters) to {target}")


if __name__ == "__main__":
    main()
