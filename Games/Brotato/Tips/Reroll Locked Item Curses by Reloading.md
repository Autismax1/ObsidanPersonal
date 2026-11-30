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
# Reroll Locked Item Curses by Reloading

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses a normal game feature (quit and resume), but it lets you manipulate the run. Skip it if you want a clean run.

> [!tip]
> With [[Fish Hook]], check the **pity chance** for cursing locked items in the **pause menu**. If the lock didn't curse the item, **exit to the main menu and resume**. You get a new roll.

## Why
- Fish Hook curses locked items with its own pity counter ([[Curse#Other ways to get curses]]), shown in the pause menu. Each locked item rolls `pity + Fish Hook %`; if none gets cursed, the pity grows, and it resets to 0 when one does.
- Checked in the code (`base_shop.gd`): pressing **Go** saves the run first, and the curse roll happens after that, when the shop closes. Nothing is saved during the wave.
- **Resume** always loads that save: you're back in the same shop, with the same items, locks, materials and pity. Press Go again for a new roll. Quit right at the start of the wave, since the wave restarts anyway.
- **Retry** after dying doesn't reroll: it restores the state from the start of the wave, after the roll.
- Combine with [[Skip Low-Rolled Cursed Limited Items]]: only keep a curse that rolled well.

## Good with
- [[Fish Hook]] (stacks up to 3), [[Creature]] (starts with a cursed Fish Hook), [[Sailor]]
- Limited items you want cursed: see [[Item Caps]]

## Bad with
- [[Gangster]]: Fish Hook never shows up in the shop ([[Hidden Effects]])
