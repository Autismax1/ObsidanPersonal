---
tags:
  - brotato/tip
  - brotato/tip/unlock
topic: unlocks
applies_to:
  - Hourglass
verified: code
added: 2026-11-30
---
# Unlock Hourglass by Quitting a Wave

[[Brotato]] › [[Tips]]

> [!tip]
> To unlock [[Hourglass]], exit to the main menu during a wave with **less than 5 seconds** left on the wave timer, then **resume** the run.

## Why
- This is the Hourglass challenge (`chal_hourglass`, value 5). Quitting from the pause menu with under 5s left sets a flag, and resuming the run completes the challenge (`menu_confirm.gd`, `main_menu.gd`).
- The flag is cleared when you start a new run instead of resuming, so you have to resume.
- Resume puts you back in the shop before that wave, so you replay it.

## Good with
- An easy early wave: quit near its end, then just replay it

## Bad with
- Nothing
