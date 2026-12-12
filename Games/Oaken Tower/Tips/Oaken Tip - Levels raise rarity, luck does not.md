---
tags:
  - oaken/tip
  - oaken/tip/shop
topic: shop
applies_to:
  - luck
  - levels
  - rarity
  - Lucky perk
verified: code
impact: core
added: 2026-12-11
---
# Levels raise rarity, luck does not

[[Oaken Tower]] › [[Oaken Tips|Tips]]

> [!tip]
> To see more Epic and Legendary items, **level up**. Luck never changes the rarity roll; it only decides whether a reroll is a lucky reroll.

## Why
- Each shop slot rolls `1–100` and reads the rarity from your level only. Legendaries start at level `3` (`1%`); from level `7` the odds stay at `20 / 30 / 30 / 20` ([[Oaken Shop Rolls]]).
- Luck is a straight percent chance that a reroll is lucky (`irandom(99) < luck`) ([[Oaken Lucky Rerolls]]).
- No perk raises the chance of a rarity or an item directly ([[Oaken Perks and Odds]]).

## Good with
- XP potions and Liquid Knowledge ([[Oaken Potions]])
- [[Oaken Tip - Reach level 5 before the copy that completes a merge]]

## Bad with
- The **Lucky** perk if you take it for better shops: it only feeds lucky rerolls ([[Oaken Perks]]).
