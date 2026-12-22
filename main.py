"""Write the warm-dark cold-floral Good Girl recipe to the output file."""

import os

TEXT = """Warm-dark, cold-floral Good Girl extrait: 100g, 22% aromatics, 8-hour wear.
Cosmetic oils only, these notes only; each must pass its IFRA category 4 limit at these grams. Top: almond 3g, coffee 2g. Bright heart: tuberose 6g, jasmine sambac 5g. Base: tonka bean 2g, cacao 2g, vanilla 2g. Perfumer's alcohol 78g.
1. Dark jar: tonka, cacao, vanilla, coffee plus 39g alcohol. Stand it in warm tap water 10 minutes, never near flame, roll until clear, then cool fully.
2. Cold jar: tuberose, jasmine, almond plus 39g alcohol, kept cool so the heart never cooks. Pour cold into dark, roll 1 minute.
Cure 28 days dark; roll daily week 1. Blotter day 7, 14, 28: coffee bites, wait 7 days; florals faint, next batch move 1g vanilla to jasmine. Cloudy: chill overnight, coffee-filter.
Patch test: 1 spray inner elbow, wait 24-48h; stop if red or itchy. Flammable: warm water only, no flame, eyes or children; never neat bitter almond oil or tonka bean.
Wear: 2 sprays, no rubbing: almond-coffee 30 min, tuberose-jasmine hours 1-2, tonka-cacao-vanilla drydown hour 4+. Label; store upright, cool, dark."""
OUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
