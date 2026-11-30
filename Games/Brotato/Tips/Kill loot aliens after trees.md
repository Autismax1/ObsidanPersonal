---
tags:
  - brotato/tip
  - brotato/tip/drops
topic: drops
applies_to:
  - loot aliens
  - trees
verified: tested
impact: core
added: 2026-11-30
---
# Kill loot aliens after trees

[[Brotato]] › [[Tips]]

> [!tip]
> When a loot alien is on the map and you're farming trees, cut the trees first and kill the loot alien **as late as possible**. Its crate lowers the crate chance of every tree after it.

## Why
- Crate chance is divided by `1 + crates already dropped this wave` ([[Materials and Crates#Crates]]). The loot alien's crate counts too, so the trees after it have a lower crate chance (half if it's the first crate this wave, then 2/3, 3/4…).
- Trees drop a consumable every time, with a `20%` crate chance before the falloff. Up to wave 20 the loot alien's crate is guaranteed (its crate chance is forced to 100%, no falloff), so killing it last costs nothing.
- Checked in the code: `main.gd` `spawn_consumables`, tree and loot alien stats (all 3 zones' trees and loot aliens).

## Good with
- [[Curious]] (+2 loot aliens every wave), [[Lure]], [[Whistle]]
- Luck and crate % builds, which make tree crates likelier

## Bad with
- The end of the wave: a loot alien killed by the end-of-wave cleanup drops nothing, so don't wait too long.
- Endless (wave 21+): the loot alien's crate is no longer guaranteed and gets the same falloff. Killing it last then lowers its own crate chance instead, so the order matters less.
