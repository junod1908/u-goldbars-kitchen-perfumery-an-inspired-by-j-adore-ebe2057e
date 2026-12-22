"""Amber Bloom: a short DIY perfume recipe entry."""

import os

ENTRY = "Amber Bloom — a beginner DIY perfume inspired by J'adore's public notes, not its proprietary formula. For one 10 ml bottle (40 drops total), add to 8 ml perfumer's alcohol in this order. Base (8): musk 3, vanilla 2, cedarwood 2, blackberry 1. Heart (20): jasmine 4, lily-of-the-valley 3, tuberose 3, freesia 2, rose 3, orchid 2, plum 2, violet 1. Top (12): pear 3, melon 2, magnolia 2, peach 2, mandarin 2, bergamot FCF 1. Use fragrance oils or diluted absolutes, one drop at a time, swirling gently after each layer; cap, then shake for 10 seconds. Macerate 2 weeks in a cool, dark place, shaking every few days, then rest 24 hours. Patch-test one spray on your inner elbow and wait 24 hours before wearing. The result is a balanced, wearable floral-fruity glow: bright fruit first, a soft white-floral heart, and a warm musky-vanilla dry-down. Label with the date; store away from heat."


def main() -> None:
    assert 1 <= len(ENTRY) <= 900, f"entry length out of range: {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
