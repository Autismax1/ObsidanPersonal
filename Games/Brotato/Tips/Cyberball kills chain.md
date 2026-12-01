---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - Cyberball
  - luck
verified: tested
impact: build
added: 2026-11-30
---
# Cyberball kills chain

[[Brotato]] › [[Tips]]

> [!tip]
> A kill by [[Cyberball]]'s damage counts as your kill, so it triggers every Cyberball again. With enough copies and Luck to one-shot enemies, one kill sets off a chain through the wave.

## Why
- On every enemy death, each Cyberball rolls `25%` to deal `25%` of your Luck (cursed `28 → 53%`), boosted by % Damage, to a random enemy (`main.gd` `_on_enemy_died`, `handle_stat_damages`). Procs in the same death add up into one hit.
- That hit is dealt in your name, so the next death runs the same rolls (`entity.gd`: kills count as yours by default). Deaths resolve one frame later, so the chain runs over several frames.
- No copy limit. Chance that a death triggers at least one hit:

| Cyberballs | Chance per death | Average chain length (each hit kills) | Average hits per death |
|---|---|---|---|
| 2 | 44% | 1.8 | 0.5 |
| 4 | 68% | 3.2 | 1 |
| 8 | 90% | 10 | 2 |
| 12 | 97% | 32 | 3 |
| 16 | 99% | 100 | 4 |

- The chain stops on the first hit that doesn't kill, so it needs Luck high enough to one-shot the wave's enemies. Endless enemy HP ends it fast ([[Endless#Keeping up]]).

## Good with
- Luck builds: one hit is `Luck × 0.25 × (1 + % Damage)`
- [[Goblet]] and [[Lich]]: chain kills trigger Goblet heals, and each heal triggers Lich's damage, which can kill and start another chain ([[Lich deals damage per heal, not per HP healed]])
- Other "damage to a random enemy" effects ([[Baby Elephant]], [[Riposte]]): their kills start chains too

## Bad with
- Bosses and elites: too much HP for a one-shot, so the chain stops there
