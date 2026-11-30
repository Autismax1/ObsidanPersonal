---
tags:
  - brotato/tip
  - brotato/tip/curse
topic: curse
applies_to:
  - endless
  - curse
verified: code
added: 2026-11-30
---
# Keep Curse Low for Endless

[[Brotato]] › [[Tips]]

> [!tip]
> In endless, your **Curse** stat makes enemies scale faster. Before a long endless run, avoid stacking Curse you don't need, and consider recycling weak cursed items.

## Why
- Endless enemy HP is `×(1 + 2.25f × (1 + √curse / 10))` and damage `×(1 + f × (1 + √curse / 25))` ([[Endless#Enemies]]). Before wave 21 `f = 0`, so Curse costs nothing there.
- The square root means the first points matter most:

| Curse | HP scaling | Damage scaling |
|---|---|---|
| 4 | ×1.2 | ×1.08 |
| 9 | ×1.3 | ×1.12 |
| 25 | ×1.5 | ×1.2 |
| 100 | ×2 | ×1.4 |

- Example at wave 40 (`f ≈ 6.3`): enemy HP `×15` with Curse 0, `×22` with Curse 25.
- Curse also raises the cursed enemy chance, which grows in endless too ([[Cursed Enemies]]).

## Good with
- [[Endless]]

## Bad with
- Runs that end at wave 20: Curse doesn't affect enemy scaling before endless
