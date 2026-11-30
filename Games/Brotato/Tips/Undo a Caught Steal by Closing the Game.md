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
# Undo a Caught Steal by Closing the Game

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses force-closing the game to undo a shop action. Skip it if you want a clean run.

> [!tip]
> As [[Gangster]], **pause once** before stealing (that saves the run). Steal the item. If the **elite icon** pops up (you got caught), close the game **without pausing** (Alt+F4 or Steam's Stop button), then start it and resume. You're back before the steal with your steal unused. Try again.

## Why
- The shop only saves the run when it opens, when you pause and when you press Go (`base_shop.gd`). Buying, rerolling and stealing aren't saved until then.
- The caught roll happens the moment you steal, and the elite icon shows it right away. Being caught adds an elite to the next wave ([[Gangster]]: chance rises with wave, price and tier, up to 95%).
- Pausing saves the run *with* the result, so close the game without opening the pause menu.

## Good with
- Expensive, high-tier steals late in the run, where the caught chance is highest
- Recycling: a stolen item recycles for the normal `25%` of its price (recycling uses the item's base value, not the `0` you paid). Steal the most expensive item even if you'll only recycle it.

## Bad with
- Anything bought or rerolled since the last save is undone too: pause right before you steal
