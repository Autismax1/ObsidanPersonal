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
# Reroll Candy Bag Stats by Reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses a normal game feature (quit and resume), but it lets you manipulate the run. Skip it if you want a clean run.

> [!tip]
> [[Candy Bag]] gives random primary stats when a wave starts. Check them in the pause menu right away. If you don't like them, exit to the main menu and resume, then press Go again for new stats.

## Why
- The stats are picked when the wave loads (`main.gd`), after the shop saved the run on **Go**. Resume loads the shop save, from before the stats were added.
- Each roll picks a random primary stat once per point, so 8 points can land on 8 different stats or stack on a few.
- **Retry** after dying also rerolls them: it restores the start-of-wave state, which is saved just before Candy Bag's stats are added.

## Good with
- [[Reroll Locked Item Curses by Reloading]]: one reload rerolls both at once

## Bad with
- Nothing; you replay only the first seconds of the wave
