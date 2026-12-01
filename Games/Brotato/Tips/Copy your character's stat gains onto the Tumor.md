---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - mutation
  - Tumor
  - stat gains
verified: tested
impact: build
added: 2026-11-30
---
# Copy your character's stat gains onto the Tumor

[[Brotato]] › [[Tips]]

> [!tip]
> A Tumor copy of a "+X% gains of …" effect multiplies the **whole** stat, from every source. Only characters have positive gains, so on [[Cyborg]], [[One Armed]] or [[Doctor]] these are the strongest copies a mutation can roll.

## Why
- A stat is `raw stat × (1 + gains / 100)` (`run_data.gd` `get_stat`, `get_stat_gain`). Gains copies add to the gains with no cap, so each one scales everything you already have and everything you get later.
- Copies come from all your positive effects, your character included ([[Mutation#Step 3: remove or copy]]). Negative gains on the character can't be removed, but positive copies offset them.
- Copy size per evolution ([[Mutation#Copy strength]]):

| Character | Gains | \|evo\| 10 | \|evo\| 26 | \|evo\| 52 | \|evo\| 130 |
|---|---|---|---|---|---|
| [[Cyborg]] | Ranged damage `+200%` | `+70%` | `+101%` | `+134%` | `+200%` |
| [[One Armed]] | all damage stats `+100%` | `+35%` | `+51%` | `+67%` | `+100%` |
| [[Doctor]] | HP regen `+100%` | `+35%` | `+51%` | `+67%` | `+100%` |
| [[Bull]], [[Builder]], [[Ranger]], [[Entrepreneur]] | `+50%` (regen, Engineering, Ranged, Harvesting) | `+18%` | `+26%` | `+34%` | `+50%` |
| [[Lucky]], [[Mage]], [[Hunter]], [[Diver]], [[Chunky]], [[Engineer]] | `+25%` | `+9%` | `+13%` | `+17%` | `+25%` |

## Good with
- Few items: each copy picks a random positive effect among all of them, so fewer effects mean a higher chance to hit the gains line ([[Mutation runs - only buy useful items]])
- [[Lucky]]: gains copies also raise its pickup damage, which scales with Luck ([[Tumor copies of chance damage stack without a cap]])

## Bad with
- Characters whose gains are all negative: there's nothing to copy
