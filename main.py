#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Prints one complete donut recipe for exactly 1 kg of high-protein flour
(bread flour, 12.5-13% protein). Every amount is weighed in grams and given
as a baker's percentage of the flour, so the whole formula can be checked
and scaled without guessing.

Run:  python3 main.py
"""

RECIPE = {
    "title": "Donut Duel: The 1 kg High-Protein Recipe",
    "yield": "31 donuts @ ~60 g dough each (about 55 g ring + hole trim)",
    "flour_g": 1000,
    "ingredients": [
        # (name, grams, baker's %, role / note)
        ("High-protein bread flour (12.5-13% protein)", 1000, 100.0,
         "the 1 kg base; high protein builds the gluten net that traps gas"),
        ("Whole milk, lukewarm (35-38 C)", 550, 55.0,
         "hydration; warm milk wakes the yeast without killing it"),
        ("Granulated sugar", 110, 11.0,
         "feeds the yeast, browns the crust, sweetens the crumb"),
        ("Instant yeast", 12, 1.2,
         "1.2% is enough for a 60-75 min bulk ferment at warm room temp"),
        ("Fine salt", 16, 1.6,
         "tightens gluten and balances sweetness; never mix directly onto yeast"),
        ("Unsalted butter, softened", 90, 9.0,
         "richness and softness; added after the dough comes together"),
        ("Large eggs (2), room temperature", 100, 10.0,
         "richness, colour and structure; weigh them, don't guess"),
        ("Vanilla extract", 5, 0.5, "aroma"),
        ("Ground nutmeg", 1, 0.1, "the bakery-smell pinch; classic donut spice"),
    ],
    "glaze_vanilla": [
        ("Powdered sugar, sifted", 240),
        ("Whole milk", 45),
        ("Melted butter", 15),
        ("Vanilla extract", 5),
    ],
    "coating_cinnamon_sugar": [
        ("Granulated sugar", 150),
        ("Ground cinnamon", 8),
        ("Melted butter, for brushing", 40),
    ],
}

STEPS = [
    ("1. Activate (5 min)",
     "Stir the instant yeast into the lukewarm milk with 1 tablespoon of the "
     "sugar. Rest 5 minutes until foamy. If nothing foams, the yeast is dead "
     "or the milk was too hot (over 43 C kills it) - start again with fresh yeast."),
    ("2. Mix (5 min)",
     "In a large bowl or stand mixer, combine the flour, remaining sugar and "
     "salt. Pour in the milk-yeast mixture, the eggs and the vanilla. Mix on low "
     "until no dry flour is left, about 3-4 minutes. Rest the dough 10 minutes "
     "(autolyse) so the flour fully hydrates before kneading."),
    ("3. Knead (10-12 min machine / 15 min by hand)",
     "Knead on medium speed, then add the softened butter a little at a time and "
     "the nutmeg. Keep kneading until the dough is smooth, elastic and passes the "
     "windowpane test: stretch a small piece thin enough to see light through it "
     "without tearing. Do NOT add extra flour while kneading - a slightly tacky "
     "dough is correct. Finished dough temperature: 26-28 C."),
    ("4. Bulk proof (60-75 min)",
     "Shape into a ball, place in a lightly oiled bowl, cover, and proof at warm "
     "room temperature (27-30 C) for 60-75 minutes, until doubled in size. "
     "Press a floured finger in: if the dent springs back slowly and leaves a "
     "faint mark, it is ready."),
    ("5. Shape (15 min)",
     "Gently deflate, roll the dough to 1.2 cm thick on a lightly floured surface, "
     "and cut rings with a 8-9 cm cutter (3 cm hole). Re-roll scraps once only. "
     "Place rings on floured parchment squares, spaced apart."),
    ("6. Final proof (30-45 min)",
     "Cover loosely and proof at 27-30 C for 30-45 minutes, until puffy and about "
     "1.5x their size. A ring is ready when a gentle poke leaves a dent that "
     "fills back slowly. Under-proofed donuts stay flat; over-proofed ones "
     "collapse and drink oil."),
    ("7. Fry (60-75 seconds per side, 175-180 C)",
     "Heat neutral oil (sunflower or canola) to 175-180 C in a deep heavy pot - "
     "use a thermometer, never guess. Fry 2-3 rings at a time, 60-75 seconds per "
     "side, until deep golden brown. Keep the oil between 175-180 C the whole "
     "time; add rings slowly so the temperature does not crash."),
    ("8. Drain and finish (5 min)",
     "Lift with a slotted spoon onto a wire rack (not paper towels) for 2 minutes. "
     "Dip the tops in vanilla glaze while still warm, or brush with melted butter "
     "and toss in cinnamon sugar. Eat within 6 hours for the softest crumb; "
     "day-old donuts revive with 8 seconds in the microwave."),
]

TIPS = [
    ("TIP 1 - Not greasy: guard the oil temperature.",
     "Greasy donuts come from oil that is too cool, not from too much oil. Fry at "
     "175-180 C, never below 170 C, fry only 2-3 rings at a time, and drain on a "
     "wire rack so steam escapes instead of condensing back into the crumb."),
    ("TIP 2 - Full rise: proof by the poke test, not by the clock.",
     "Times shift with room temperature. Judge by size (doubled in bulk, 1.5x "
     "after shaping) and by the poke test: a dent that springs back slowly means "
     "ready. A dent that snaps back instantly needs more time; one that stays "
     "sunken means over-proofed - fry it anyway, it will still taste good."),
    ("TIP 3 - Stay soft: weigh everything and don't over-flour.",
     "Softness lives in the numbers: 55% milk plus the eggs gives about 57% "
     "effective hydration, and the butter and eggs keep the crumb tender. Weigh "
     "every ingredient on a scale, keep extra flour off the bench while kneading, "
     "and glaze while warm so the coating seals in moisture."),
]


def total_dough_weight() -> int:
    return sum(g for _, g, _, _ in RECIPE["ingredients"])


def effective_hydration_pct() -> float:
    # Water inside milk (~87%), eggs (~75%) and butter (~16%), over flour.
    milk = 550 * 0.87
    eggs = 100 * 0.75
    butter = 90 * 0.16
    return (milk + eggs + butter) / 1000 * 100


def print_recipe() -> None:
    print("=" * 64)
    print(RECIPE["title"])
    print("=" * 64)
    print(f"Yield: {RECIPE['yield']}")
    print("Flour: 1 kg high-protein bread flour (12.5-13% protein)")
    print()
    print("INGREDIENTS (weighed in grams; % = baker's % of flour)")
    print("-" * 64)
    for name, grams, pct, note in RECIPE["ingredients"]:
        print(f"  {name:<46} {grams:>5} g  ({pct:>5.1f}%)")
        print(f"      {note}")
    total = total_dough_weight()
    print("-" * 64)
    print(f"  TOTAL DOUGH WEIGHT{'':<32} {total:>5} g")
    print(f"  Effective hydration (water in milk + eggs + butter): "
          f"{effective_hydration_pct():.1f}%")
    print(f"  Check: 31 donuts x 60 g = 1860 g; dough is {total} g, "
          f"so each ring is ~{total // 31} g before trimming.")
    print()
    print("METHOD")
    print("-" * 64)
    for heading, body in STEPS:
        print(f"{heading}\n  {body}\n")
    print("TOPPING / GLAZE 1 - Classic vanilla glaze")
    print("-" * 64)
    for name, grams in RECIPE["glaze_vanilla"]:
        print(f"  {name:<46} {grams:>5} g")
    print("  Whisk until smooth and ribbon-like. Dip donut tops while warm; "
          "sets in 5 minutes.\n")
    print("TOPPING / GLAZE 2 - Cinnamon sugar coating")
    print("-" * 64)
    for name, grams in RECIPE["coating_cinnamon_sugar"]:
        print(f"  {name:<46} {grams:>5} g")
    print("  Mix sugar and cinnamon. Brush warm donuts with melted butter, "
          "toss in the mix until coated.\n")
    print("THREE FAIL-PROOF TIPS")
    print("-" * 64)
    for heading, body in TIPS:
        print(f"{heading}\n  {body}\n")
    print("=" * 64)
    print("Baked with a scale, a thermometer and patience. Enjoy.")
    print("=" * 64)


if __name__ == "__main__":
    print_recipe()
