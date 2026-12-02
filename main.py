"""One Pound, One Perfect Banana Cake (make.fun entry v1).

Writes the v1 banana cake recipe (996 characters, ASCII) to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "The cake that smells like Sunday morning: one pound (454 g) each of "
    "flour, butter, sugar, eggs, very ripe bananas. Flour 454 g, butter "
    "454 g, sugar 454 g, 9 large eggs 454 g, bananas 454 g, peeled, plus "
    "2 tsp baking powder (10 g), 1 tsp soda (5 g), 1/2 tsp salt (3 g), "
    "2 tsp vanilla (10 ml). Oven 180C (350F); a buttered 23x13 cm loaf "
    "tin. Cream butter and sugar 4 minutes to pale silk. Eggs one at a "
    "time, then vanilla; fold in mashed bananas. Sift dry goods over the "
    "bowl; fold until flour just vanishes. Bake 55-65 minutes until top "
    "is burnished gold, crust cracks a little, skewer comes out clean. "
    "Cool 10 minutes, then lift out. It slices moist and tight-crumbed, "
    "buttery at the edges, banana all the way through. Variations: "
    "dark-chocolate chunks folded in (100 g); a cinnamon-sugar crust "
    "(2 tbsp sugar, 10 g; 1 tsp cinnamon, 3 g). Tips: the blacker the "
    "bananas, the louder the flavour; a gentle fold keeps the crumb "
    "moist; the middle rack and a shut door for 50 minutes give the even "
    "rise."
)


def validate_entry(text):
    """Gate check: UTF-8 text of 1-1000 characters, not whitespace only."""
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be whitespace only"
    text.encode("utf-8")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    text = validate_entry(ENTRY)
    write_entry("/output/entry.txt", text)


if __name__ == "__main__":
    main()
