---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - Ghost
  - Ethereal weapons
verified: code
impact: build
added: 2026-11-30
---
# Ghost's Ethereal bonus is flat damage

[[Brotato]] › [[Tips]]

> [!tip]
> [[Ghost]]'s "Ethereal weapons: +10% Damage" is actually **+10 base damage** per hit on every Ethereal weapon, before scaling and % Damage. It helps low-damage weapons most, so cheap Ghost weapons are worth more on Ghost than their tooltip suggests.

## Why
- The bonus uses the stat `damage`, not `percent_damage`, so it's added to the weapon's base damage (`weapon_service.gd`, class bonus). Only `percent_damage` bonuses would be a %.

| Weapon | Base damage | With Ghost | Gain |
|---|---|---|---|
| [[Ghost Flint]] I | `6` | `16` | `+167%` |
| [[Ghost Scepter]] I | `10` | `20` | `+100%` |
| [[Ghost Axe]] I | `12` | `22` | `+83%` |
| [[Ghost Flint]] IV | `20` | `30` | `+50%` |
| [[Scythe]] | `150` | `160` | `+7%` |

- It applies per weapon, so every Ethereal weapon gets it. Each Ghost weapon also keeps its own "+1 stat every 20 kills" counter.
- An [[Ammosaurus]] copying an Ethereal weapon gets the `+10` too: its weapon is built with the original's classes ([[Let the Ammosaurus copy a Ghost weapon]]).

## Good with
- Several low-tier Ghost weapons: the flat bonus counts fully on each
- Ethereal set bonus: `+6` to `+30` dodge, on top of Ghost's own dodge cap of `90%` ([[Weapon Classes#Ethereal]])

## Bad with
- [[Scythe]]: its base damage is too high for `+10` to matter
