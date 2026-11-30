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
# Quit Instead of Retry for a Clean Record

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> This uses a normal game feature (quit and resume), but it lets you manipulate the run. Skip it if you want a clean run.

> [!tip]
> If a wave is going badly, pause and **exit to the main menu before you die**, then resume. You replay the wave from the shop, like Retry, but your record doesn't get the **R** (retried) tag.

## Why
- **Retry** (accessibility setting "Retry wave") adds 1 to the run's retry count. Your best result per character then shows ` - R1`, ` - R2`… after the difficulty (`retry_wave.gd`, `utils.gd`).
- **Resume** loads the save from the shop before the wave and doesn't touch the retry count.
- You must quit **before** dying: when the last player dies, the game deletes the saved run straight away (`main.gd` `_on_player_died`).

## Limits
- **Cosmetic only:** the retry count is used for nothing but your best-result record per character. A later run at the same difficulty with fewer retries replaces the record, but no unlock or challenge checks it.
- **It doesn't fix a weak build:** you replay the wave from the same shop, with the same items, stats and materials. If the build can't handle the wave, it fails again.
- **Timing:** quit too early and you can't tell yet if the wave is lost. Quit too late and you're dead, and the save is gone. Retry has neither problem.
- So it's only worth it if a clean record matters to you, and only for waves lost to a mistake or bad luck, not to the build.

## Good with
- [[Reroll Locked Item Curses by Reloading]], [[Reroll Candy Bag Stats by Reloading]]: the same reload rerolls those too

## Bad with
- Things rolled when you leave the shop get rerolled (Fish Hook curses, Candy Bag stats), good or bad
