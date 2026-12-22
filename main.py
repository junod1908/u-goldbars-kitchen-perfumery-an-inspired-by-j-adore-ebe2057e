"""Kitchen Perfumery: An Inspired-by J'adore Recipe (make.fun).

Writes one short DIY perfume recipe to /output/entry.txt: Amber Bloom, an
original inspired-by blend of J'adore's public notes for one 10 ml bottle,
with drop amounts for all 18 notes, a base-to-heart-to-top mixing order,
a maceration time and a patch-test note.
"""

import os

BASE = (
    "Base: musk fragrance oil 3 drops, vanilla fragrance oil 2, "
    "cedarwood essential oil 1, blackberry fragrance oil 2."
)
HEART = (
    "Heart: jasmine fragrance oil 3, lily-of-the-valley fragrance oil 3, "
    "tuberose fragrance oil 3, freesia fragrance oil 2, rose fragrance oil 2, "
    "orchid fragrance oil 2, plum fragrance oil 2, violet fragrance oil 3."
)
TOP = (
    "Top: pear fragrance oil 2, melon fragrance oil 1, "
    "magnolia fragrance oil 2, peach fragrance oil 2, "
    "mandarin essential oil 2, bergamot essential oil 3."
)
METHOD = (
    "With a dropper, add base, heart, then top to a clean 10 ml bottle; "
    "swirl after each group. Add 8 ml perfumer's alcohol (or high-proof "
    "vodka), cap and shake gently. Macerate 2 weeks in a cool dark spot; "
    "patch-test on inner arm 24 h before use. Wears as a bright pear-melon "
    "opening, lush floral heart and soft musk-vanilla dry-down."
)
ENTRY = "\n".join(
    [
        "Amber Bloom \u2014 original inspired-by blend of J'adore's public notes (10 ml)",
        BASE,
        HEART,
        TOP,
        METHOD,
    ]
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
