---
tags:
  - brotato/tip
  - brotato/tip/curse
topic: curse
applies_to:
  - endless
  - curse
verified: tested
impact: build
added: 2026-11-30
---

# Curse cost in endless

[[Brotato]] › [[Tips]]

> [!tip]
> In endless, the **Curse** stat makes enemies scale faster. A cursed item pays off only if its extra damage over the normal version is bigger than the extra enemy HP its Curse adds. The first Curse points cost the most.

## Why
- Endless enemy HP is `×(1 + 2.25f × (1 + √curse / 10))`, damage `×(1 + f × (1 + √curse / 25))` ([[Endless#Enemies]]). Before wave 21 `f = 0`, so Curse doesn't change enemy scaling.
- Late in endless, extra enemy HP from Curse approaches `(1 + √new / 10) / (1 + √old / 10)`. Because of the square root, `+8` Curse costs `+28%` HP from Curse 0, but only `+6%` from Curse 16.
- From wave 23 to 45, enemy HP grows `12–19%` per wave anyway ([[Endless#Keeping up]]). So Curse can be counted in waves: the HP it adds equals that many waves of extra endless growth.

## Extra enemy HP from Curse
| Curse | Wave 30 | Wave 40 | Wave 50+ | In waves, wave 40 |
|---|---|---|---|---|
| 0 → 4 | +14% | +19% | +20% | 1.1 |
| 0 → 8 | +20% | +26% | +28% | 1.5 |
| 8 → 16 | +7% | +9% | +9% | 0.55 |
| 16 → 24 | +5% | +6% | +6% | 0.4 |
| 25 → 33 | +4% | +5% | +5% | 0.3 |

Extra enemy damage is less than half of that. Curse also raises the cursed enemy chance, which grows in endless too ([[Cursed Enemies]]).

## Judging a cursed item
- **Damage gain:** the cursed roll's extra bonus over the normal item, as a share of your total damage. Flat stats count by your weapons' scaling with that stat.
- **Cost:** the row for your current Curse and the item's Curse added.
- **Fixed bonuses** (one-time stats, scaling) keep the same share or shrink as the build grows. With Curse 0 they need `+20–28%` of your total damage to pay off.
- **Per-wave bonuses** (e.g. stats at the end of every wave) grow every wave held, so their gain keeps rising while the Curse cost stays the same.
- **With Curse 16+,** extra Curse costs at most about half a wave, so most good rolls pay off.

## Good with
- [[Endless]], [[Skip low-rolled cursed limited items]]

## Bad with
- Runs that end at wave 20: Curse doesn't change enemy scaling before endless
