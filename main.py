#!/usr/bin/env python3
"""Write the Good Girl inspired-by kitchen perfumery recipe to entry.txt.

Pure Python standard library, deterministic, no network. The recipe uses
only the seven public notes (almond, coffee, tuberose, jasmine sambac,
tonka bean, cacao, vanilla); perfumer's alcohol is the carrier, not a
scent note. Formula: 10.0 g of note oils in 40.0 g of carrier = a 50 g
batch at 20% concentration, every amount weighable on a 0.1 g scale.
"""

import os
from pathlib import Path

RECIPE = """Good Girl, inspired (not the original) — 50g kitchen batch, 20% perfume oil
Weigh (0.1g scale) into a clean glass: tuberose 2.6g, jasmine sambac 1.8g, coffee 1.4g, vanilla 1.4g, tonka bean 1.1g, almond 1.0g, cacao 0.7g (10.0g total); add perfumer's alcohol (carrier, not a scent note) 40.0g.
Use perfumery-grade oils/absolutes/extracts only, and never exceed any supplier's stated max-use rate; if one is lower than this formula, scale that note down and make up the weight with alcohol.
Stir gently until clear, seal in dark glass, macerate cool and dark 4 weeks, shaking gently daily for week 1, then weekly. Rest 48 hours after bottling before judging it.
Patch test first: one spray on inner elbow, wait 24-48 hours; use only if no redness/itching, stop if irritation occurs. Keep away from eyes, broken skin, children and flame — alcohol is flammable. Never wear the undiluted oils.
Expect bright tuberose-jasmine over coffee-cacao, settling into sweet almond, tonka and vanilla."""


NOTES = ("almond", "coffee", "tuberose", "jasmine sambac",
         "tonka bean", "cacao", "vanilla")
GRAMS = (1.0, 1.4, 2.6, 1.8, 1.1, 0.7, 1.4)  # sums to 10.0 g of oils


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert abs(sum(GRAMS) - 10.0) < 1e-9
    for note in NOTES:
        assert note in RECIPE, note
    for required in ("macerate", "4 weeks", "Patch test", "40.0g"):
        assert required in RECIPE, required
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
