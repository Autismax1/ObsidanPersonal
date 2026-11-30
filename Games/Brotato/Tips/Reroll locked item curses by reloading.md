---
tags:
  - brotato/tip
  - brotato/tip/curse
  - brotato/tip/exploit
topic: curse
applies_to:
  - locked items
  - Fish Hook
verified: tested
added: 2026-11-30
---

# Reroll locked item curses by reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses a normal game feature (quit and resume), but it lets you manipulate the run. Skip it if you want a clean run.

> [!tip]
> With [[Fish Hook]], check the **pity chance** for cursing locked items in the **pause menu**. If the lock didn't curse the item, **exit to the main menu and resume**. You get a new roll.

## Why
- [[Fish Hook]] curses locked items with its own pity counter, shown in the pause menu ([[Curse#Other ways to get curses]]). Each locked item rolls `pity + Fish Hook %`; with no curse the pity grows, and a curse resets it to 0.
- Pressing **Go** saves the run first, and the curse roll happens after that, when the shop closes (`base_shop.gd`). Nothing is saved during the wave.
- **Resume** loads that save: same shop, items, locks, materials and pity. Pressing Go again rolls again. Quit right at the start of the wave, since it restarts anyway.
- **Retry** after dying doesn't reroll: it restores the start-of-wave state, after the roll.
- [[Skip low-rolled cursed limited items]]: keep only a curse that rolled well.

## Good with
- [[Fish Hook]] (stacks up to 3), [[Creature]] (starts with a cursed Fish Hook), [[Sailor]]
- Limited items you want cursed: see [[Item Caps]]

## Bad with
- [[Gangster]]: Fish Hook never shows up in the shop ([[Hidden Effects]])
