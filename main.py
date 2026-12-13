"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe (1 to 1000 characters) to entry.txt.

Craft, from the visible pattern of the finished Sauvage at Home
leaderboard (titles stressing a weighed batch, a stated strength
such as 30 g at 20%, and proportions closing at 100%) plus this
bounty's judge brief: every material is weighed in grams to
0.01 g, the concentrate closes at exactly 10.00 g / 100%, the
dilution is exact (1.80 g concentrate + 8.20 g alcohol = 10.00 g
at 18%), and the finish covers maceration, how to judge when it
has settled, patch-testing, application and storage. The spine
is handled knowingly: Safraleine for saffron, ambroxan and Iso E
Super for the amberwood/ambergris body, ethyl maltol for the
sugar-cane sweetness, fir balsam and cedar underneath, oakmoss
kept tiny and atranol-free. Drafts listing drops were cut: drops
do not add up, and the brief rewards proportions a first-time
blender can really mix. A longer draft naming every tool was
trimmed to fit the 1000-character gate without losing a step.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

# Concentrate amounts mirrored from ENTRY, in centigrams (0.01 g) so the
# total can be checked exactly with integers instead of float sums.
# If ENTRY's proportions are ever edited, update this table too; the
# assertions in main() then catch any drift from 10.00 g / 100%.
CONCENTRATE_CENTIGRAMS = (
    ("ambroxan", 250),
    ("Iso E Super", 200),
    ("Hedione", 150),
    ("jasmine absolute 10%", 80),
    ("ethyl maltol 10% in PG", 70),
    ("Safraleine 10%", 60),
    ("Atlas cedarwood", 60),
    ("benzyl salicylate", 60),
    ("fir balsam absolute 50%", 50),
    ("atranol-free oakmoss absolute 10%", 20),
)
CONCENTRATE_IN_BATCH_CENTIGRAMS = 180  # 1.80 g of the 10.00 g batch
ALCOHOL_CENTIGRAMS = 820  # 8.20 g; 180 / (180 + 820) = 18%

ENTRY = (
    "Baccarat Rouge 540 at home: 10.00 g EDP at 18%, weighed to 0.01 g. "
    "Original inspired-by blend from public notes, not the commercial "
    "formula. Materials from a DIY-perfumery supplier; 0.01 g scale, "
    "amber spray bottle.\n"
    "Concentrate (10.00 g = 100%): ambroxan 2.50, Iso E Super "
    "(amberwood body) 2.00, Hedione 1.50, jasmine absolute 10% 0.80, "
    "ethyl maltol 10% in PG (sugar-cane sweetness) 0.70, Safraleine "
    "10% (saffron) 0.60, Atlas cedarwood 0.60, benzyl salicylate 0.60, "
    "fir balsam absolute 50% 0.50, atranol-free oakmoss absolute 10% "
    "0.20.\n"
    "Mix liquids first, ambroxan last; warm jar in 35 C water off heat, "
    "stir clear. Combine 1.80 g concentrate + 8.20 g perfumer's alcohol. "
    "Seal, shake 30 seconds, macerate 14 days cool/dark, shaking daily "
    "for 7 days, rest 48 hours; chill/paper-filter only if cloudy.\n"
    "Settled when saffron softens and sweet amber-wood lasts 6 hours "
    "on a blotter. Patch-test; wear 2 sprays on pulse points, not "
    "broken skin. Store upright, cool, dark, away from flame; use in "
    "12 months."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1 to 1000 characters"
    total = sum(grams for _, grams in CONCENTRATE_CENTIGRAMS)
    assert total == 1000, f"concentrate must total 10.00 g, got {total / 100:.2f} g"
    for name, grams in CONCENTRATE_CENTIGRAMS:
        assert f"{grams / 100:.2f}" in ENTRY, f"{name} amount missing from ENTRY"
    batch = CONCENTRATE_IN_BATCH_CENTIGRAMS + ALCOHOL_CENTIGRAMS
    assert batch == 1000, "batch must total 10.00 g"
    assert CONCENTRATE_IN_BATCH_CENTIGRAMS * 100 == 18 * batch, "must be 18%"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
