---
tags:
  - brotato/tip
  - brotato/tip/exploit
topic: runs
applies_to:
  - retry wave
verified: code
added: 2026-11-30
---

# Quit instead of retry for a clean record

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses quit and resume to manipulate the run. Skip it for a clean run.

> [!tip]
> To replay a lost wave without the **R** (retried) tag on your record, pause and exit to the main menu **before dying**, then resume.

## Why
- **Retry** (accessibility setting "Retry wave") adds 1 to the retry count, shown as ` - R1`, ` - R2`… on your best result per character (`retry_wave.gd`, `utils.gd`).
- **Resume** loads the save from the shop before the wave and leaves the retry count unchanged.
- When the last player dies, the game deletes the saved run (`main.gd` `_on_player_died`), so only Retry is left.

## Limits
- The retry count only decides which record counts as your best per character. No unlock or challenge reads it.
- The wave replays with the same items, stats and materials, so a build that can't handle it fails again.
- Quitting early means guessing whether the wave is lost; quitting late means dying and losing the save. Retry has neither problem.
- Worth it only for a clean record, and only for waves lost to a mistake or bad luck.

## Bad with
- Things rolled on leaving the shop (Fish Hook curses, Candy Bag stats) get rerolled too, good or bad
