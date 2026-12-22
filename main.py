# SPDX-License-Identifier: MIT
import os

# Golden One-Ten Decigram: 110g, 19.8g fragrance + 90.2g alcohol.
# Vanilla heaviest 3.3g, bergamot smallest 0.2g. Checkpoints 8.0/17.4/19.8.
RECIPE = (
    "Golden One-Ten Decigram, a J'adore-inspired perfume for one "
    "110g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 90.2g perfumer's alcohol, base "
    "first: vanilla 3.3g, musk 2.2g, cedar 1.5g, blackberry 1.0g; "
    "scale checkpoint 8.0g, reweigh if it misses. Heart next: "
    "jasmine 2.5g, rose 2.0g, lily-of-the-valley 1.2g, tuberose "
    "0.9g, freesia 0.8g, plum 0.8g, orchid 0.7g, violet 0.5g; "
    "checkpoint 17.4g. Top last: pear 0.6g, magnolia 0.5g, melon "
    "0.4g, peach 0.4g, mandarin 0.3g, bergamot 0.2g, smallest "
    "because it shouts; checkpoint 19.8g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
