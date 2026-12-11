---
tags:
  - oaken/shop
---
# Oaken Family Weighting

[[Oaken Tower]] › Shop › Family Weighting · related: [[Oaken Shop Rolls]]

> [!summary] At a glance
> - From **level 2**, after the slot's rarity is rolled, each item of that rarity gets a weight from the **types you already own**.
> - An item scores `units` = sum over its types of the units you own of that type, capped at `4`.
> - At the cap an item is about **`1.7×`** as likely as an item with no matching type (a bit less for common at levels 2–4: `1.6×`).
> - Weighting never changes **rarity**, only which item of that rarity you get.
> - Level 1 has no weighting.

^glance

## What counts as owned
- Every owned item (`obj_itemParent` instance) adds to its own types:
  - plain item: `+1` per type it has
  - item with 1★ or more (`triple ≥ 1`, see [[Oaken Stars and Merging]]): `+3` per type, also at 2★ and 3★
- Types are the item's type icons (`typeArray`), both the pack types (Flame, Frosty, Holy …) and the item kinds (Sword, Bow, Potion …). The first entry of `typeArray` is skipped.
- Items in the shop do not count, frozen ones neither.

## Formula
For one slot, with `n` = number of items in the rolled rarity's pool and `p` = that rarity's chance at your level (for example `0.30` for rare):

```
units(item) = min(4, Σ owned units of each type the item has)
s           = clamp(1.2 − 0.5·p, 0.7, 1.0)
target(item)= min(0.999, (1/n) · (1 + 0.7·s · units/4))
weight(item)= target · (n − 1) / max(1 − target, 0.000001)
```
The item is then picked with `random(total weight)`. If every weight is `0`, it falls back to an even pick.

- `s = 1` whenever the rarity's chance is `40%` or less, so almost every case is the full `1.7×`.
- Only common at levels `2–4` gets less: level 2 (`65%`) → `1.61×`, level 3 (`54%`) → `1.65×`, level 4 (`50%`) → `1.67×`.

## How big the effect is
Relative chance of one item vs. an item with no matching type, pool of `30` items:

| Matching units | 0 | 1 | 2 | 3 | 4+ |
|---|---|---|---|---|---|
| Relative chance | 1.00× | 1.18× | 1.37× | 1.55× | 1.74× |

- Example: `5` of `30` epics match your build at the cap. One of them shows up in an epic slot `26%` of the time instead of `17%`.
- In small pools the boost is a little larger (`1.89×` at `n = 8`), because of the `(n − 1)/(1 − target)` step.

## What this means
- Owning **4 units** of a type is enough. More copies don't raise the weight further.
- Items with **two of your types** reach the cap faster (each type adds).
- A starred item counts `3`, so one starred Flame item plus one other Flame item already caps Flame items.
- The bonus never makes a rarity more likely: to see more legendaries you need levels ([[Oaken Shop Rolls]]).

> [!info] Source
> `__pick_weighted_by_owned_types` and `__owned_type_units_from_inventory` (inside `obj_itemSpawner` User Event 0). Checked in the code only. See [[About Oaken Tower]].
