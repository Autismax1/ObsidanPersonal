---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - mutation
  - Tumor
  - Lucky
  - luck
verified: code
impact: build
added: 2026-11-30
---
# Tumor copies of chance damage stack without a cap

[[Brotato]] › [[Tips]]

> [!tip]
> Copies of "deal damage when …" effects merge into one Tumor line that adds up **both** chance and damage. Past `100%` chance the hit always lands, and the game keeps copying it, so every further copy only adds damage. [[Lucky]]'s pickup damage reaches `100%` after 2–4 copies.

## Why
- Copies of the same effect merge, and for these effects the merge adds chance and damage % (`dlc_2_data.gd` `add_effect_to_tumor_effects`). The line rolls once per event: hit if `random < chance`, so chance above `100%` means every time.
- Most chance effects stop being copied once maxed. These aren't on that list, so copying never stops (Lich's heal damage is blacklisted).
- Each copy is the source value scaled by copy strength, rounded up ([[Mutation#Copy strength]], [[Small effects copy at full value]]).

| Source | Triggers on | One copy at \|evo\| 10 | At \|evo\| 52 | Copies for `100%` (evo 10 / 52) |
|---|---|---|---|---|
| [[Lucky]] | material pickup | `+6%` Luck dmg, `+27%` chance | `+11%`, `+51%` | 4 / 2 |
| [[Baby Elephant]] | material pickup | `+9%` Luck dmg, `+9%` chance | `+17%`, `+17%` | 12 / 6 |
| [[Cyberball]] | enemy death | `+9%` Luck dmg, `+9%` chance | `+17%`, `+17%` | 12 / 6 |
| [[Riposte]] | dodge | `+105%` Melee dmg, `+35%` chance | `+201%`, `+67%` | 3 / 2 |

- Lucky's other effects copy too: `Luck +100` copies as `+35` at \|evo\| 10 and `+67` at 52, and `+25%` Luck gains stack, so every hit also grows.
- Damage is `stat × summed % × (1 + % Damage)`, to a random enemy.

## Good with
- [[Lucky]] as a mutation run: the character is in the pick pool ([[Mutation#Step 1: pick the item]])
- [[Cyberball kills chain]]: a guaranteed Tumor hit on every death keeps the chain going
- Material attraction and pickup range: more pickups, more hits

## Bad with
- Copies are random among all your positive effects: more items dilute the pool ([[Mutation runs - only buy useful items]])
