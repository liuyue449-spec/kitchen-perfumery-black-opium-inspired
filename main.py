"""Kitchen Perfumery: a beginner inspired-by Black Opium recipe.

The entry is one recipe text of at most 1000 characters: grams for a
50 g batch, mixing steps, maceration/curing, and patch-test safety.
It is built only on the publicly known notes (black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli, cedar), with
coffee and vanilla leading, the white flowers in the heart, and
patchouli and cedar anchoring the dry-down.
"""

import os

# (material, grams) -- the fragrance concentrate, before the carrier.
INGREDIENTS = [
    ("coffee CO2 extract", 1.8),
    ("vanilla absolute", 1.7),
    ("jasmine absolute", 0.9),
    ("orange blossom absolute", 0.7),
    ("cedarwood oil", 0.7),
    ("pear accord", 0.6),
    ("patchouli oil", 0.5),
    ("pink pepper oil", 0.3),
    ("ethyl vanillin", 0.3),
]
ALCOHOL_G = 42.5  # perfumer's alcohol or 190-proof ethanol

LINES = [
    "Midnight Coffee-Vanilla, inspired by Black Opium's notes.",
    "Top: pear, pink pepper. Heart: coffee, jasmine, orange blossom. "
    "Base: vanilla, patchouli, cedar.",
    "Makes ~55ml at 15%, 50.0g total. Use a 0.1g scale and glass/spray "
    "bottles.",
    "Weigh: perfumer's alcohol/190-proof ethanol 42.5g; coffee CO2 "
    "extract 1.8g; vanilla absolute 1.7g; jasmine absolute 0.9g; orange "
    "blossom absolute 0.7g; cedarwood oil 0.7g; pear accord 0.6g; "
    "patchouli oil 0.5g; pink pepper oil 0.3g; ethyl vanillin 0.3g.",
    "1) Tare bottle on scale; add ethyl vanillin + alcohol, swirl till "
    "dissolved.",
    "2) Add absolutes/oils one by one, swirling each time. Cap; "
    "label/date.",
    "3) Keep dark/cool; shake gently daily, week 1. Macerate 3 weeks, "
    "cure 1 more. Filter (coffee filter) only if cloudy; decant to "
    "spray bottle.",
    "Safety: patch-test inner elbow, wait 24h before wearing. Never "
    "apply undiluted materials to skin. Avoid eyes/broken skin; keep "
    "from flames/children; don't swallow; stop if irritated. Check "
    "supplier allergen/usage limits.",
]

ENTRY = "\n".join(LINES)


def check(text: str) -> None:
    """Hold the entry to the gate and to its own arithmetic."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    text.encode("utf-8")
    concentrate = round(sum(grams for _, grams in INGREDIENTS), 1)
    assert concentrate == 7.5, concentrate
    assert round(concentrate + ALCOHOL_G, 1) == 50.0
    assert round(concentrate / 50.0, 2) == 0.15  # 15% strength


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
