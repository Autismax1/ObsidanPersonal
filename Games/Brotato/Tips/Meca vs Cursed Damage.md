---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - meca
  - curse
verified: code
added: 2026-11-30
---
# Meca vs Cursed Damage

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

## Exceptions
- **Burning, shrapnel and [[Carbon Bow]] sub-effects:** a curse boosts them, meca doesn't. Weapons that deal most of their damage this way can still favour the curse.
- **Landmines and dart traps** ([[Screwdriver]], [[Awl]]): the other way round. Meca boosts their damage, a curse only makes them spawn faster.
- A curse rolls once. Meca needs the parts: 45 parts for 9 mechanizes, see [[Meca Rank Costs]].
- Cursed weapons can't be mechanized ([[Meca#One mechanize]]).

## Good with
- [[Meca Rank Costs]], [[Meca vs Mutation]]
