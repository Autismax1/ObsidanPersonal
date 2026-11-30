---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - meca
  - curse
verified: code
impact: core
added: 2026-11-30
---
# Meca vs cursed damage

[[Brotato]] › [[Tips]]

> [!summary] At a glance
> - A weapon mechanized **9 times** (45 parts) out-damages the **best possible cursed roll** of the same weapon. This holds for every weapon tier with 3+ base damage.
> - At 8 mechanizes it's about even: base damage ties or wins, but scaling is a hair lower (`+108%` vs `+110%`).
> - Crit damage pulls ahead much earlier, from **5** mechanizes.

^glance

## Numbers
Best cursed roll: `+110%` damage and scaling, `+22%` crit damage ([[Curse#Curse strength]]). Meca: `+3%` damage and scaling, `+2%` crit damage per part spent ([[Meca#Meca power]]).

| Mechanizes | Parts | Damage and scaling | Crit damage | vs best curse |
|---|---|---|---|---|
| 5 | 15 | `+45%` | `+30%` | crit already higher |
| 8 | 36 | `+108%` | `+72%` | base damage ties or wins, scaling slightly lower |
| **9** | **45** | **`+135%`** | `+90%` | **higher on damage, scaling and crit** |
| 10 | 55 | `+165%` | `+110%` | |
| 12 | 78 | `+234%` | `+156%` | |

Checked against every tier of all 95 weapons (320 tiers), public build:
- **9 mechanizes:** base damage strictly higher on 301 tiers, equal on the rest.
- **10 mechanizes:** also strictly higher on tiers with base damage 2 ([[Pan Flute]] I, [[Machinegun]] I, [[Minigun]] III, [[Chain Gun]] IV).
- **12 mechanizes:** also strictly higher on tiers with base damage 1 ([[Wand]], [[Torch]], [[Hand]], [[Flamethrower]]). Both versions round up to the same small number before that. Their scaling, which is most of their damage, is already higher from 9.

## Exceptions: weapon effects
The numbers above are the weapon's own hit. Meca boosts only **structures** among a weapon's effects; a curse boosts almost every effect.

| Effect | Curse | Meca |
|---|---|---|
| Burning, shrapnel / projectiles on hit, [[Carbon Bow]] burn and mines | ✓ | – |
| Explosion chance below 100%, slows, stat gains, thresholds and other effect values | ✓ | – |
| Explosions | follow the weapon's damage | follow the weapon's damage |
| Turrets ([[Wrench]], [[Crowbar]]) | ✓ damage | ✓ damage and fire rate |
| Landmines and dart traps ([[Screwdriver]], [[Awl]]) | spawn faster only | ✓ damage and spawn rate |
| Fire puddles ([[Molotov]]), [[Light Saber]] deflect | – | – |

So for weapons whose damage comes mostly from an effect (e.g. [[Torch]] or [[Flamethrower]] burning), the curse can still win, however many times you mechanize.
- A curse rolls once. Meca needs the parts: 45 parts for 9 mechanizes, see [[Meca rank costs]].
- Cursed weapons can't be mechanized ([[Meca#One mechanize]]).

## Good with
- [[Meca rank costs]], [[Meca vs mutation]]
