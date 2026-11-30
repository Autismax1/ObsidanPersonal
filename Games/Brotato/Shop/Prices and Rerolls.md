---
tags:
  - brotato/shop
---
# Prices and Rerolls

[[Brotato]] › [[Shop Item Rolls]] › Prices and Rerolls

> [!summary] At a glance
> - Price: `(base + wave + base × wave × 0.1) × (1 + items price %)`.
> - Reroll: `int(0.75·wave) + d·(rerolls this shop + 1)`, with `d = int(max(1, 0.4·wave·√(1 + endless factor)))`; outside endless that is `int(max(1, 0.4·wave))`.
> - Recycling gives `25%` of the item's current price, plus recycling gains %.

^glance

## Item price
- Weapons also apply weapons price %.
- **Locked items** keep the wave they were rolled in, so their price stays at that wave's price ([[Curse#Why low curses show up late]]).
- [[Danger Levels#Danger 6 (Nightmare)|Nightmare]] raises the 0.1 to 0.11, a hidden effect. See [[Hidden Effects]].
- In endless, prices grow with the endless factor.

## Reroll price
- Reroll price % reduces it, down to 10% at most.
- **Level-up rerolls** use the same formula with their own count, which runs over all level-ups of one end-of-wave screen. They don't raise the shop's reroll price.
- **Empty shop:** when no item is left (bought, stolen, dismantled or banned), the next reroll is free and doesn't raise the reroll price. Locked items count as filled slots.

## Recycling
- An item worth 1 always recycles for 1.
- Selling a meca weapon also refunds every meca part spent on it. See [[Meca]].

## Dismantle (Primal Dread)
- Pay gold to turn a shop weapon into **1 meca part**. See [[Evolution Drops#Meca parts]].
```
price = max(1, round(price(11, wave) × (1 + dismantle price %) × (1 − recycling gains %)))
```
- `price(11, wave)` is the item price formula with base 11, so items price % and weapons price % apply too.
- **Recycling gains also lower it:** [[Entrepreneur]] (`+25%`) and [[Recycling Machine]] (`+35%`) together give `×0.4`. [[Titanium Excess]] is `−25%` dismantle price each, max 3.
- Wave 20: `53` base, `21` with both recycling gains, `13` with 3 Titanium Excess, `5` with all of them.
