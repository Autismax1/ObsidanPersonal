---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - self-damage
  - on-hit effects
verified: tested
impact: build
added: 2026-11-30
---
# Self-damage triggers on-hit effects every second

[[Brotato]] › [[Tips]]

> [!tip]
> HP lost every second ([[Blood Donation]], [[Bloody Hand]], [[Magma Boots]], [[Scythe]], [[Sick]]) counts as taking damage. Every second it triggers all "when you take damage" effects, without an enemy hitting you.

## Why
- The loss is one damage tick per second through the normal damage code, summed over all sources. It ignores armor, dodge and iframes, so it always lands (`player.gd` `_on_LoseHealthTimer_timeout`, `take_damage`).
- Every tick that deals damage runs the on-hit effects: explode on hit, temporary stats on hit, spines, decaying stats, time shift, and the below-HP effects.

| Effect | Source | Every second |
|---|---|---|
| Explode on hit | [[Bull]] (`100%`), [[Krakens Eye]] (`50%`) | an explosion around you |
| `+%` Damage until wave end | [[Masochist]] (`+5%`), [[Scythe]] (`+3%`) | grows all wave |
| Spines on hit | [[Infected Skin]] (`33%` each) | spines |
| Decaying speed | [[Saltwater]] | `+10` Speed, refreshed |
| Time shift | [[Time Shifter]] | enemies slowed |
| Below-HP effects | [[Sunken Bell]], [[Pocket Watch]] | trigger as soon as HP drops low enough |

## Good with
- [[Sick]]: loses 1 HP per second from the start, no item needed
- [[Bull]] with [[Blood Donation]] or [[Magma Boots]]: an explosion every second
- HP regen or lifesteal to cover the loss ([[Healing]])

## Bad with
- [[Triangle Of Power]]: its on-hit effect is `−2%` Damage, so you lose Damage every second
- [[Wounded]]: any damage kills it, so the first tick ends the run. Its bans cover the items until endless, but not the [[Scythe]]
