---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - level-ups
  - endless
verified: tested
impact: niche
added: 2026-11-30
---

# Banned level-ups return from wave 20

[[Brotato]] › [[Tips]]

> [!tip]
> A character's banned level-up stats can show up again in level-ups from **wave 20** on, endless included.

## Why
- Level-up choices skip banned stats only while the wave is below 20 (`item_service.gd` `get_upgrades`).
- Each character's banned level-ups are in its note (`banned_level_ups`, [[Characters]]).

## Good with
- [[Endless]] runs
- Banned stats the character can still use

## Bad with
- Bans of stats that do nothing for the character, e.g. `−100%` gains or a weapon type it can't use. Check its starting effects before picking.
