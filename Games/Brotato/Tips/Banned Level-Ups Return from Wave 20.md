---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - level-ups
  - endless
verified: code
added: 2026-11-30
---
# Banned Level-Ups Return from Wave 20

[[Brotato]] › [[Tips]]

> [!tip]
> A character's banned level-up stats (e.g. Dodge for [[Time Shifter]], HP stats for [[Wounded]]) **can show up again** in the level-ups from **wave 20** on. Going endless? Take them, if the stat still works for your character.

## Why
- Level-up choices skip banned stats only while `current wave < 20` (`item_service.gd` `get_upgrades`). From wave 20 (and in endless), the ban isn't checked.
- Each character's banned level-ups are in its note (`banned_level_ups`), e.g. [[Wounded]]: Armor, Max HP, HP regen, Lifesteal. [[Arsonist]]: Melee, Ranged and Engineering. [[Time Shifter]]: Dodge. [[Droid]]: Max HP, HP regen, Lifesteal.

## Good with
- Characters whose banned stat still helps them, e.g. Armor or Max HP for a character that can still use them

## Bad with
- Bans that exist because the stat does nothing, e.g. a gain modifier of `−100%` or a weapon type you can't use. Check the character's starting effects first.
- Runs that end at wave 20: only the last level-ups are affected
