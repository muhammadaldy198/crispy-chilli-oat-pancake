"""Write the breakfast recipe to /output/entry.txt."""

import os

# One pan, basic fridge staples, ready before a morning class.
# Crisp edge, soft centre, chilli oil over the top.
# Amounts are for one hungry student, no leftovers to store.
MESSAGE = """Fridge-Raid Crispy Chilli Oat Pancake
Serves 1, one pan, 9 minutes. About 40g protein.
Ingredients: 2 eggs; 60g rolled oats; 100g Greek yogurt; 80g frozen peas; 30g grated cheddar; 1 spring onion, sliced; 1/2 tsp smoked paprika; 1/4 tsp salt; 1 tsp cooking oil; 1 tsp chilli oil.
1. Stir eggs, oats, yogurt, paprika and salt in a mug; rest 2 minutes while a non-stick pan heats on medium-high.
2. Add cooking oil and peas; fry 2 minutes, shaking once, until a few peas blister and sweeten.
3. Pour in the batter, spread to the edges, scatter cheddar and spring onion; cover and cook 3 minutes until set with a soft centre.
4. Loosen the crisp, lacy edge, slide onto a plate and fold in half. Spoon over chilli oil and eat at once: crunchy bottom, creamy middle, salty cheese, sweet peas, warm chilli finish."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
