---
tags:
  - brotato/tip
  - brotato/tip/shopping
topic: shopping
applies_to:
  - Gangster
  - stealing
  - elites
verified: tested
impact: build
added: 2026-11-30
---
# Getting caught stealing gives a legendary crate

[[Brotato]] › [[Tips]]

> [!tip]
> As [[Gangster]], getting caught stealing adds an elite to the next wave, and every elite drops a **legendary crate** up to wave 20. With a build that kills elites, getting caught is a gain.

## Why
- Being caught adds a neutral elite from the current zone to the next wave (`base_shop.gd`).
- All elites are bosses in the code and have a `100%` crate chance, forced past the crate falloff up to wave 20. A boss crate is always legendary up to wave 20 (`main.gd`, `item_service.gd`, [[Materials and Crates#Crates]]).

## Good with
- Strong builds from the mid game on
- Expensive, high-tier steals: they raise the caught chance, up to `95%`

## Bad with
- Weak builds: an extra elite can end the run
- Endless: elites drop a normal crate there, with the falloff ([[Endless#Shop and drops]])
- [[Reroll by reloading#Close the game without pausing|Reroll by reloading]]: undo only when the extra elite is a risk
