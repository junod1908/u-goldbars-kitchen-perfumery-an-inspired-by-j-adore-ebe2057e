"""Amber Bloom: a homemade perfume recipe for the make.fun entry.

Running this file writes the recipe text to /output/entry.txt.
"""

import os

ENTRY = (
    "Amber Bloom, a do-it-yourself perfume inspired by J'adore's published "
    "notes rather than its secret formula. Into a clean 10 ml bottle with "
    "8 ml perfumer's alcohol, drop the base first: musk 3 drops, vanilla 2, "
    "cedarwood 1, blackberry 2. Follow with the heart: jasmine 3, "
    "lily-of-the-valley 3, tuberose 3, freesia 2, rose 2, orchid 2, plum 2, "
    "violet 3. Finish with the top: pear 2, melon 1, magnolia 2, peach 2, "
    "mandarin 2, bergamot FCF 3. Swirl after every layer, cap the bottle, "
    "and shake gently for ten seconds. Leave it in a cool dark drawer for "
    "two weeks to macerate, shaking every other day. Before wearing, "
    "patch-test one drop on the inner arm and wait a full day. Expect a "
    "bright fruity opening, a lush white-floral middle, and a soft musky "
    "vanilla dry-down that stays close to the skin all night. Beginners: "
    "use fragrance oils, label the bottle with the date, and keep it away "
    "from sunlight."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
