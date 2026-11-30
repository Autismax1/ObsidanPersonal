---
tags:
  - brotato/tip
  - brotato/tip/healing
topic: healing
applies_to:
  - Lich
  - heal items
verified: code
impact: build
added: 2026-11-30
---
# Lich deals damage per heal, not per HP healed

[[Brotato]] › [[Tips]]

> [!tip]
> [[Lich]] deals `100%` of Max HP to a random enemy on **every heal**, whether it heals `1` HP or `50`. Many small heals beat few big ones, and heals only happen below full HP, so a steady self-damage source keeps the damage going.

## Why
- Each heal that restores at least `1` HP sends one "healed" event; Lich's effect deals its damage once per event (`main.gd` `on_player_healed`). At full HP nothing is healed and nothing is dealt.
- Damage is `100%` Max HP, boosted by % Damage (Lich gains only half of % Damage).

| Heal source | Heal events | Cap |
|---|---|---|
| Lifesteal | 1 per proc | `10` per second |
| HP regen | 1 per tick, `(regen + 1.25) / 11.25` per second | ticks in the same frame merge into one |
| [[Cute Monkey]] | 1 per material picked up (chance) | none |
| [[Goblet]], [[Tentacle]], [[Eldritch Figurine]] | 1 per kill (chance) | none |
| [[Turret Healing]] | 1 per turret shot that hits you | none |

- Self-damage ([[Blood Donation]], [[Magma Boots]], [[Bloody Hand]], [[Scythe]]) removes HP every second, so heals keep landing at high HP ([[Self-damage triggers on-hit effects every second]]).
- More heal sources: [[Healing]].

## Good with
- Max HP items: they raise every hit
- [[Cute Monkey]] stacks with material-heavy builds

## Bad with
- [[Torture]]: it blocks every heal, so Lich deals nothing
- Few big heals (fruit, Adrenaline): one hit each, however much they heal
