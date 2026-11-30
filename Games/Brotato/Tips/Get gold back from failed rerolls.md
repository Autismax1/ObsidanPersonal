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

# Get gold back from failed rerolls

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses force-closing the game to undo shop actions. Skip it for a clean run.

> [!tip]
> When hunting one item, pause once (which saves the run), then reroll. After finding it, buy it and pause to save. When the reroll budget runs out without it, close the game **without pausing** (Alt+F4 or Steam's Stop button) and resume: gold and reroll price are back.

## Why
- The shop saves the run only when it opens, when you pause and when you press Go (`base_shop.gd`). Rerolls in between aren't saved.
- Resume restores the saved shop, gold and reroll count ([[Prices and Rerolls]]). Later rerolls are new random rolls, so only the rerolls that found the item cost gold.

## Good with
- Hunting a weapon to combine or a key item

## Bad with
- Purchases and steals since the last save are undone too
