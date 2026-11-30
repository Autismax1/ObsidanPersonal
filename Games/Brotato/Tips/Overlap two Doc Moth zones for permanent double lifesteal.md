---
tags:
  - brotato/tip
  - brotato/tip/healing
  - brotato/tip/exploit
topic: healing
applies_to:
  - Doc Moth
  - lifesteal
verified: code
impact: build
added: 2026-11-30
---
# Overlap two Doc Moth zones for permanent double lifesteal

[[Brotato]] › [[Tips]]

> [!warning] Exploit
> Uses a bug in how Doc Moth zones store their effect. Skip it for a clean run.

> [!tip]
> With 2+ [[Doc Moth]], stand in two zones at once once during a wave. From then on every lifesteal proc heals `2` HP instead of `1`, also outside the zones, for the rest of the run.

## Why
- Each zone turns on `double_lifesteal_bonus` on entry and restores the previous value on exit (`doc_moth.gd`, `effect.gd` REPLACE storage).
- All moths share one effect resource, so there's only one saved value. Entering a second zone while inside the first saves "on", and every exit after that restores "on", in any order.
- Nothing resets the flag at wave start or end, and it's saved with the run, so it survives reloading too. Selling the Doc Moths doesn't reset it either.
- HP regen isn't affected: its bonus is summed per zone and removed correctly on exit ([[Doc Moth#How it works]]).
- Lifesteal mechanics: [[Healing]].

## Good with
- Lifesteal builds: [[Lifesteal vs HP regen]], [[Vampire]], [[Sick]]
- Bigger zones (cursed Doc Moth), which overlap more easily

## Bad with
- Characters that never get Doc Moth: [[Droid]], [[Druid]], [[Golem]], [[Wounded]] (until endless)
