---
tags:
  - brotato/tip
  - brotato/tip/evolution
  - brotato/tip/curse
topic: evolution
applies_to:
  - mutation
  - curse
verified: tested
impact: build
added: 2026-11-30
---
# Cursed items make stronger Tumor copies

[[Brotato]] › [[Tips]]

> [!tip]
> Mutation can copy effects from cursed items onto the Tumor, and the copy keeps the curse boost. A cursed item's effects make bigger Tumor copies than the same item uncursed.

## Why
- Copy candidates are the positive effects of **all** your items (`dlc_2_data.gd` `_get_copy_candidates`). Only the item that mutates must be uncursed ([[Mutation#Step 1: pick the item]]).
- The copy duplicates the effect with its current value, so a curse boost of `+10% → +110%` is copied too, then scaled by copy strength ([[Mutation#Copy strength]]).
- Each effect is one candidate, so an item with more positive effects is copied more often.

## Good with
- [[Mutation runs - only buy useful items]]: a cursed useful item is a stronger copy source
- High-rolled cursed items: [[Skip low-rolled cursed limited items]]

## Bad with
- Cursed items can't mutate themselves, so their downsides can't be removed
- Endless: the extra Curse makes enemies scale faster ([[Curse cost in endless]])
