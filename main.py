import os

TEXT = """Pandan-Coconut Donuts (12)
Dough: 500g bread flour; 60g sugar; 7g instant yeast; 5g fine salt; 180ml full-fat coconut milk (40°C); 70ml whole milk (40°C); 1 large egg (50g); 1 tsp pandan extract; 60g soft butter.
Glaze: 200g icing sugar, sifted; 45ml coconut milk; 10g melted butter; 1/4 tsp salt; 30g toasted shredded coconut.
1. Whisk flour, sugar, yeast, salt. Add milks, egg, pandan; mix shaggy. Rest 10 min.
2. Knead 6 min; add butter in 3 parts; knead 6-8 min until smooth, elastic, slightly tacky (thin windowpane).
3. Cover; rise 24-27°C, 60-75 min, until doubled.
4. Roll lightly floured to 12mm. Cut 12 x 8cm rounds, 3cm holes; reroll scraps once.
5. On floured parchment, cover, proof 30-40 min until puffy; a dent springs back slowly.
6. Heat 1 litre neutral oil (5cm deep) to 175°C. Fry 3 at a time, 60-90 sec/side, deep golden, oil 170-180°C. Drain 2 min.
7. Whisk glaze thick, pourable. Dip warm tops, drip 10 sec, add coconut. Set 15 min. Pillowy pandan, creamy coconut; eat today."""


def main():
    assert 1 <= len(TEXT) <= 1000, "entry text must fit the 1-1000 character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
