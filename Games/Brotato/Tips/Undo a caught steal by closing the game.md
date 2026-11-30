---
tags:
  - brotato/tip
  - brotato/tip/shopping
  - brotato/tip/exploit
topic: shopping
applies_to:
  - Gangster
  - stealing
verified: code
added: 2026-11-30
---

# Undo a caught steal by closing the game

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses force-closing the game to undo shop actions. Skip it for a clean run.

> [!tip]
> As [[Gangster]], pause once before stealing, which saves the run. When the elite icon pops up after the steal, close the game **without pausing** (Alt+F4 or Steam's Stop button) and resume. The steal is unused again.

## Why
- The shop saves the run only when it opens, when you pause and when you press Go (`base_shop.gd`). Buying, rerolling and stealing in between aren't saved.
- The caught roll happens on stealing, and the elite icon shows it at once. Being caught adds an elite to the next wave; the chance rises with wave, price and tier, up to `95%` ([[Gangster]]).
- Pausing saves the result, so the game has to be closed without the pause menu.

## Good with
- Expensive, high-tier steals late in the run, where the caught chance is highest
- Recycling: a stolen item recycles for the normal `25%` of its price, since recycling uses the item's base value, not the `0` paid

## Bad with
- Strong builds: the extra elite drops a legendary crate up to wave 20 ([[Getting caught stealing gives a legendary crate]])
- Purchases and rerolls since the last save are undone too
