---
tags:
  - brotato/tip
  - brotato/tip/exploit
topic: stats
applies_to:
  - Candy Bag
verified: code
added: 2026-11-30
---

# Reroll Candy Bag stats by reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses quit and resume to manipulate the run. Skip it for a clean run.

> [!tip]
> [[Candy Bag]] adds random primary stats when a wave starts. Check them in the pause menu at the start of the wave. To reroll, exit to the main menu, resume and press Go again.

## Why
- The stats are picked when the wave loads (`main.gd`), after the shop saved the run on **Go**. Resume loads that save, from before the stats were added.
- Each point picks a random primary stat, so `+8` can be 8 different stats or a few stacked.
- **Retry** after dying also rerolls them: the start-of-wave state is saved before Candy Bag adds its stats.

## Good with
- [[Reroll locked item curses by reloading]]: one reload rerolls both
