---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - meca
  - combining
verified: tested
impact: core
added: 2026-11-30
---
# Mechanize copies before combining

[[Brotato]] › [[Tips]]

> [!tip]
> Spread mechanizes over several copies of a weapon at low rank, then combine them. The combined weapon gets the same meca power for the same parts, more stats, and a cheaper next mechanize.

## Why
- Combining adds both weapons' meca power, parts and picked stats, and keeps the **higher** rank, not the sum (`item_service.gd`, [[Meca#Combining and selling]]).
- Meca power is always the total parts spent, so damage per part is the same either way ([[Meca#Meca power]]).
- Low ranks give the most stat per part ([[Meca#Stat value by rank]]): Max HP is `3` for 1 part at rank 1 and `12` for 8 parts at rank 8.
- The next mechanize costs rank + 1 ([[Meca rank costs]]). Two rank-4 copies (20 parts) combine into power 20 at rank 4, so the next one costs 5. One weapon at power 21 is rank 6, so its next one costs 7.
- Shop meca weapons arrive at rank 1 with a picked stat and 1 power, paid with gold only.

| Parts | One weapon | Two copies, combined |
|---|---|---|
| 12 | R4 + 2 parts left: 4 stat picks | R3 + R3: 6 stat picks |
| 20 | R5 + 5 left: 5 picks | R4 + R4: 8 picks |
| 36 | R8: 8 picks | R5 + R5 + 6 left: 10 picks |

## Good with
- [[Recycle cheap meca weapons for parts]], [[Meca vs cursed damage]]

## Bad with
- Tier IV weapons: they can't be combined
- Few weapon slots: each copy takes one until combined
