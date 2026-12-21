# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun competition](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/joyrichh/makefun-u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/joyrichh/makefun-u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Entry for the make.fun bounty [Good Girl, Inspired: A Kitchen Perfumery Recipe](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13).

`main.py` is pure Python standard library. It deterministically writes one
inspired-by perfume recipe (under 1000 characters) to `/output/entry.txt`,
using only the seven public notes — almond, coffee, tuberose, jasmine
sambac, tonka bean, cacao, vanilla — as a 50 g batch at 20% concentration
(10.0 g of note oils in 40.0 g of perfumer's alcohol carrier), with mixing,
4-week maceration/curing, and patch-test safety steps:

> Good Girl, inspired (not the original) — 50g kitchen batch, 20% perfume oil
> Weigh (0.1g scale) into a clean glass: tuberose 2.6g, jasmine sambac 1.8g, coffee 1.4g, vanilla 1.4g, tonka bean 1.1g, almond 1.0g, cacao 0.7g (10.0g total); add perfumer's alcohol (carrier, not a scent note) 40.0g.
> Use perfumery-grade oils/absolutes/extracts only, and never exceed any supplier's stated max-use rate; if one is lower than this formula, scale that note down and make up the weight with alcohol.
> Stir gently until clear, seal in dark glass, macerate cool and dark 4 weeks, shaking gently daily for week 1, then weekly. Rest 48 hours after bottling before judging it.
> Patch test first: one spray on inner elbow, wait 24-48 hours; use only if no redness/itching, stop if irritation occurs. Keep away from eyes, broken skin, children and flame — alcohol is flammable. Never wear the undiluted oils.
> Expect bright tuberose-jasmine over coffee-cacao, settling into sweet almond, tonka and vanilla.

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else, e.g. for local testing:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
