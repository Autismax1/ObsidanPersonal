---
tags:
  - brotato/tip
  - brotato/tip/curse
topic: curse
applies_to:
  - cursed weapons
  - combining
verified: tested
impact: build
added: 2026-11-30
---
# Combine cursed weapons to raise their curse

[[Brotato]] › [[Tips]]

> [!tip]
> Combining a cursed weapon with a copy (plain or cursed) re-rolls its curse at the current wave, and no value can land below the weapon's shown curse level. Combining can only raise a curse, and later waves raise it more.

## Why
- If either weapon is cursed, the combined weapon is cursed and gets a new curse roll (`item_service.gd` `_curse_upgrade`).
- Every roll of the new weapon (damage, scaling, each effect) is at least the **highest** roll of the two inputs, which is the shown curse level ([[Curse#Curse strength]]). Values that rolled low before are lifted to that level or above.
- A plain copy is enough: its curse level counts as `0`, so the floor comes from the cursed one.
- The new roll uses the current wave: `40% + 2% × min(20, wave − 1) ± 30%`. A wave-5 weapon averages `48%`; re-rolled at wave 15 it averages `68%`, at wave 21+ `80%`.

## Good with
- Low-rolled cursed weapons from early waves
- Buying plain copies of a cursed weapon you own

## Bad with
- Tier IV weapons: they can't be combined
- Cursed weapons can't be mechanized ([[Meca#One mechanize]])
- Endless: a higher tier adds more Curse ([[Curse cost in endless]])
