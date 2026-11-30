---
tags:
  - brotato/tip
  - brotato/tip/shopping
  - brotato/tip/exploit
topic: shopping
applies_to:
  - rerolls
verified: code
added: 2026-11-30
---
# Get Gold Back from Failed Rerolls

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses force-closing the game to undo shop actions. Skip it if you want a clean run.

> [!tip]
> Looking for one specific item? **Pause once** (that saves the run), then reroll. If you find it, buy it and pause to save. If you run out of the gold you wanted to spend, close the game **without pausing** (Alt+F4 or Steam's Stop button) and resume: your gold and reroll price are back.

## Why
- The shop only saves the run when it opens, when you pause and when you press Go (`base_shop.gd`). Rerolls in between aren't saved.
- Resume restores the saved shop, gold and reroll count ([[Prices and Rerolls]]). The next rerolls are new random rolls, so failed reroll gold is never lost.

## Good with
- Hunting a weapon to combine or a key item, e.g. with [[Reroll Locked Item Curses by Reloading]]

## Bad with
- Purchases and steals since the last save are undone too: pause right after a good buy
