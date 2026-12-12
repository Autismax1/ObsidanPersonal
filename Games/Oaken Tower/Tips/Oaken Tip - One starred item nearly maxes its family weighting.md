---
tags:
  - oaken/tip
  - oaken/tip/shop
topic: shop
applies_to:
  - family weighting
  - stars
  - item types
verified: code
impact: build
added: 2026-12-11
---
# One starred item nearly maxes its family weighting

[[Oaken Tower]] › [[Oaken Tips|Tips]]

> [!tip]
> A 1★ item counts **3** for each of its types in the shop weighting, the same as three plain items. One starred item plus any other item of that type reaches the cap of `4`: from there, more items of that type don't make matching items any likelier.

## Why
- Owned units per type: `+1` for a plain item, `+3` for any item at 1★ or more (2★ and 3★ too) ([[Oaken Family Weighting#What counts as owned]]).
- An item's score is the sum over its types, capped at `4`; at the cap it is about `1.7×` as likely as a non-matching item of the same rarity ([[Oaken Family Weighting#How big the effect is]]).
- Types include both the pack (Flame, Frosty …) and the kind (Sword, Bow …), so a starred Flame Sword pushes both Flame items and Swords.

## Good with
- Building around one pack: a starred item early (from level 2 the weighting is on)
- [[Oaken Tip - Levels raise rarity, luck does not]]

## Bad with
- Hunting a different family: owned types never lower other items, but they take share from them.
- Weighting never changes rarity, only which item of that rarity you get.
