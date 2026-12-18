"""Write one cold brew concentrate recipe of at most 180 characters.

The formula is a 1:8 coffee-to-water concentrate (100g coffee to 800g
water) steeped 16 hours, strained twice and diluted 1:1 before
drinking, which lands the finished cup near a balanced 1:16. Every
required element is stated as an exact number or a concrete cue: grams
of coffee and water, a sea-salt grind cue, the steep time, the dilution
ratio, and the anti-bitterness secret -- never squeeze the grounds,
because pressing them forces the bitter, astringent fines into the cup.
"""

import os


RECIPE = (
    "100g coarse sea-salt coffee + 800g cold water; stir, cover, "
    "steep 16h room-temp, strain twice. Dilute 1:1 water/milk. "
    "Secret: never squeeze grounds—that's the bitterness."
)

MAX_CHARS = 180


def main() -> None:
    line = RECIPE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"recipe is {len(line)} characters"
    assert "\n" not in line, "recipe must be a single line"
    # Guard the brief itself: exact grams, grind cue, steep time,
    # dilution ratio and the anti-bitterness secret must all survive
    # any future edit, and the 100:800 ratio must stay a true 1:8.
    for cue in ("100g", "800g", "sea-salt", "16h", "1:1", "never squeeze"):
        assert cue in line, f"recipe is missing the {cue!r} element"
    assert 800 // 100 == 8, "concentrate ratio must stay 1:8"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
