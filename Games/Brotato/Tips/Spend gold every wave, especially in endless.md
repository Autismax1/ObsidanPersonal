---
tags:
  - brotato/tip
  - brotato/tip/shopping
topic: shopping
applies_to:
  - gold
  - rerolls
  - endless
verified: tested
impact: core
added: 2026-11-30
---
# Spend gold every wave, especially in endless

[[Brotato]] › [[Tips]]

> [!tip]
> Unspent gold buys less every wave: prices rise `4–8%` per wave up to wave 20 and `5–12%` per wave in endless. Spend it in the current shop, on items and on rerolls, unless an effect pays for holding gold.

## Why
- Item price is `(base + wave + base × wave × 0.1) × (1 + f/5)`; `f` is the endless factor, `0` until wave 20 ([[Prices and Rerolls#Item price]], [[Endless]]).
- Rerolls cost `int(0.75 × wave) + d × (rerolls this shop + 1)`, with `d = int(max(1, 0.4 × wave × √(1 + f)))`. The step resets every shop, so a few rerolls every wave cost less than many in one shop.
- Income doesn't keep up in endless: materials per enemy don't scale with `f`, and harvesting loses `20%` per wave ([[Endless#You]]).

| Wave | Base-30 item | Base-100 item | Price vs previous wave | 1st reroll | 5 rerolls in one shop |
|---|---|---|---|---|---|
| 10 | 70 | 210 | +5–6% | 11 | 95 |
| 20 | 110 | 320 | +4% | 23 | 195 |
| 30 | 183 | 524 | +6% | 39 | 365 |
| 40 | 429 | 1220 | +12% | 73 | 795 |
| 50 | 1299 | 3672 | +11% | 135 | 1655 |

Before items price % and reroll price %.

## Compared with selling
- Before endless, recycling returns `25%` of the current price, so an owned item's resale value grows with the wave like prices do ([[Weapon price from recycle value]]).
- In endless, recycling ignores the endless price factor, so items lose resale value against shop prices: `×9` shop price to recycle value at wave 40.

## Good with
- [[Entrepreneur]]: unspent materials are lost at the start of every wave anyway
- Locking: a locked item keeps the price of the wave it appeared in ([[Curse#Why low curses show up late]])

## Bad with
- [[Piggy Bank]]: `+20%` of held gold at wave start beats price growth, up to wave 20 (not in endless)
- [[Saver]] (`+1%` damage per 25 materials), [[Padding]] (`+1` Max HP per 80 materials), [[Streamer]] (earns a % of held materials while standing still): held gold is worth more
- Saving for one expensive item: lock it instead
