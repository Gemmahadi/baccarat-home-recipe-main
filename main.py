import os

# Beats of the trio-locked recipe (Ren #3155 + Blue #3159): two-tier recipe card.
# Tier A exact concentrate per 10 ml, dilute 15-20%, macerate 2-4 weeks.
# Tier B kitchen version, honestly "inspired, not a clone". No claim of
# identical/original formula. Patch test + use limits included.
HEADER = "BR540 AT HOME \u2014 inspired-by, not a clone, not the original formula."
MATERIALS = (
    "MATERIALS \u2014 Tier A concentrate, 10 ml. Aromachemicals from a perfumery "
    "supplier online: Iso E Super 3.0 ml, Hedione 2.5 ml, Ambroxan 2.0 ml, "
    "cedarwood 1.0 ml, fir balsam 0.5 ml, jasmine absolute 0.5 ml, saffron accord 0.5 ml."
)
BLEND = (
    "BLEND \u2014 Ambroxan and saffron first, the amber-saffron spine, then Iso E "
    "Super and Hedione, then cedarwood and fir balsam, jasmine last. Swirl, rest 24 hours."
)
DILUTE = "DILUTE \u2014 15\u201320% in perfumer's alcohol: 2 ml concentrate + 8 ml alcohol = 20%."
MACERATE = "MACERATE \u2014 2\u20134 weeks in a dark glass bottle, cool place, shake weekly."
TIER_B = (
    "TIER B \u2014 kitchen version, inspired, not a clone. In 10 ml jojoba oil: "
    "cedarwood 8 drops, jasmine absolute 4 drops, saffron threads steeped overnight "
    "in a teaspoon of warm jojoba, 2 drops. Shake, rest 1 week."
)
SAFETY = (
    "SAFETY \u2014 patch test inside your arm, wait 24 hours. 1\u20132 dabs on pulse "
    "points only. Store dark and cool; use within 12 months."
)

ENTRY = HEADER + "\n\n" + "\n".join([MATERIALS, BLEND, DILUTE, MACERATE, TIER_B, SAFETY])


def check_entry(text):
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 chars"
    assert text.strip(), "entry must not be only whitespace"
    return True


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
