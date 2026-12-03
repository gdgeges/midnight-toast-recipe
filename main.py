"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt.
The recipe uses one slice of bread and four pantry ingredients:
peanut butter, honey, chili crisp, and flaky salt.
"""

import os

ENTRY = (
    "Midnight Peanut, Honey & Chili-Crunch Toast\n"
    "One thick slice of white sandwich bread. Pantry: 2 tbsp crunchy peanut butter, "
    "1 tsp honey, 1 tsp chili crisp, 1 pinch flaky salt. Toaster and knife only.\n"
    "1. Toast dark golden, crisp at the edges; rest 30 seconds so it stays crunchy under the spread.\n"
    "2. Spread peanut butter edge to edge while hot, until glossy and molten.\n"
    "3. Zigzag on the honey; stir the chili crisp, spoon it over with red oil and crunchy flakes, "
    "then scatter salt last so it pops.\n"
    "First bite: shattering crust, warm creamy peanut, sweet heat blooming, salty sparkle to finish."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
