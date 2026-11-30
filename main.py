#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (UTF-8, under 1000 characters, as the gate requires).
Pure stdlib, deterministic: the same bytes on every run.
"""
import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS (makes 40)

DOUGH: 1 kg high-protein flour, 15 g instant yeast, 120 g caster sugar, 12 g salt, 4 eggs, 420 ml warm milk (38 C), 80 g soft butter, 1 tsp vanilla.

1. Mix flour, yeast, sugar, salt. Add beaten eggs, milk and vanilla; stir to a shaggy dough. Rest 10 min.
2. Knead 12 min by hand (8 in a mixer) to windowpane. Work in the butter; knead 3 min more.
3. Proof 60-75 min at 27 C until doubled. Roll 1.5 cm thick; cut 8 cm rings with a 2.5 cm hole.
4. Proof the rings 30-40 min until puffy; a dent springs back slowly.
5. Fry at 170-175 C, 60-75 sec a side, deep golden. Drain on a rack.

TOPPINGS: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar: toss hot donuts in 150 g sugar + 2 tsp cinnamon.

TIPS: (1) Not greasy: hold oil at 170-175 C; fry 3-4 at a time. (2) Full rise: proof warm and draught-free; never rush it. (3) Stay soft: rest the dough fully, handle rings gently; eat within 6 hours or freeze."""

def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE.encode('utf-8'))} bytes to {out}")

if __name__ == "__main__":
    main()
