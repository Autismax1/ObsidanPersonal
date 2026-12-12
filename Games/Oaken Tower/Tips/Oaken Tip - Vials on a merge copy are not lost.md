---
tags:
  - oaken/tip
  - oaken/tip/stars
topic: stars
applies_to:
  - vials
  - merging
  - Time Vial
  - Jar of Charges
verified: code
impact: build
added: 2026-12-11
---
# Vials on a merge copy are not lost

[[Oaken Tower]] › [[Oaken Tips|Tips]]

> [!tip]
> Use vials and buffs on any copy without waiting for the merge: the merged item **keeps every bonus** of all copies on top of its doubled base. For cooldown it is enough to improve **one** copy: the merge takes the lowest cooldown and the highest charges.

## Why
- For each copy the merge adds `stat − Orig·2^star` (its bonus) to the new item: `stat = Orig·2^n + Σ bonus` ([[Oaken Stars and Merging#Formula]]). This covers damage, crit, poison, burn, shield, bleed, heal, multicast, shock, slow and price.
- Cooldown is the minimum of the copies, charges, iron and lifesteal the maximum, wax the sum.
- Example: three Air Blasts (`30` damage), one with `+3` from a vial → 1★ with `63` damage.

## Good with
- Damage, Crit, Shield, Heal, Poison and Burn vials, Time Vial, Jar of Charges ([[Oaken Potions]])

## Bad with
- Haste: the merge doesn't carry haste, so haste on a copy that disappears may be lost (not checked which copy stays).
- Two copies with cooldown buffs: only the best one counts, the other is wasted.
