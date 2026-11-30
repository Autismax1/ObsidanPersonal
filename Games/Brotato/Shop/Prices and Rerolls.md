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
- **Empty shop:** when no item is left (bought, stolen, dismantled or banned), the next reroll is free and doesn't raise the reroll price. Locked items count as filled slots.

## Recycling
- An item worth 1 always recycles for 1.
- Selling a meca weapon also refunds every meca part spent on it. See [[Meca]].

## Dismantle (Primal Dread)
- Pay gold (base 11, scales with wave) to turn a shop weapon into **1 meca part**. See [[Evolution Drops#Meca parts]].
