# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/dian566/kitchen-perfumery-dec15/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/dian566/kitchen-perfumery-dec15/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

This repo holds an entry for the make.fun bounty **Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe**: one short, simple DIY perfume recipe built only from the public notes — blackcurrant and pear on top; iris, jasmine and orange blossom at the heart; praline, vanilla, patchouli and tonka bean at the base. Full brief at [make.fun](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b).

## The entry

> Pear & Praline, Kitchen-Belle 30.0g (original inspired-by La Vie Est Belle, public notes only)
> Top: blackcurrant accord 0.6g, pear accord 0.8g.
> Heart: iris/orris oil 0.5g, jasmine oil 0.5g, orange blossom oil 0.4g.
> Base: praline accord 0.7g, vanilla oil 0.6g, patchouli oil 0.2g, tonka bean oil 0.2g.
> Plus perfumer's alcohol 25.5g. Total 30.0g.
> Mix: on a 0.1g kitchen scale, weigh base oils into a clean glass bottle first, then heart, then top; swirl 30 seconds. Add the alcohol, cap, and shake gently 1 minute.
> Macerate: rest capped in a dark cupboard 14 days, shaking once a day for the first week; then pour into a spray bottle. It smells sweetest after day 10.
> Safety: patch-test one spray on your inner wrist and wait 24 hours before wearing; stop use if it irritates.

A 30.0 g beginner batch: 4.5 g of fragrance oils (15%, eau-de-parfum strength) plus 25.5 g perfumer's alcohol. Every amount is at least 0.2 g, so a 0.1 g kitchen scale can weigh it, and the amounts add up exactly. It is an original inspired-by blend from public notes, not the proprietary formula.

## How it runs

`main.py` is a small deterministic script. It validates the recipe against the bounty gate (non-blank, at most 800 characters, valid UTF-8), checks every public note is named, every gram amount is stated and weighable, the total is exactly 30.0 g, steps run mix → macerate → safety, and exactly one patch-test note closes it — then writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
- **Prize:** $2 total, top 5 paid (1st place $0.80)
- **Entry fee:** free
- **Deadline:** 16 Dec 2026, 07:05 WIB (2026-12-16T00:05:00Z)
- **License:** MIT
