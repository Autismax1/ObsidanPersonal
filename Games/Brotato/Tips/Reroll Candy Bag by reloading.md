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

# Reroll Candy Bag by reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses quit and resume to manipulate the run. Skip it for a clean run.

> [!tip]
> [[Candy Bag]] rolls 2 things after the shop saves on **Go**: random primary stats and a `10%` chance for an extra elite. Both show within the first second of the wave. To reroll, exit to the main menu, resume and press Go again.

## Why
- The shop saves the run on Go, then rolls the extra elite chance (`base_shop.gd`). The stats are picked when the wave loads (`main.gd`). Resume loads the save from before both.
- Each stat point picks a random primary stat, so `+8` can be 8 different stats or a few stacked. Check them in the pause menu.
- The extra elite spawns `1` second into the wave. Every elite drops a legendary crate up to wave 20 ([[Getting caught stealing gives a legendary crate]]).
- **Retry** after dying rerolls the stats (the start-of-wave state is saved before Candy Bag adds them) but keeps the extra elite roll.

## Good with
- [[Reroll locked item curses by reloading]]: one reload rerolls all three
- Builds that kill elites easily, to reload for the extra elite

## Bad with
- Endless: elites drop a normal crate there
