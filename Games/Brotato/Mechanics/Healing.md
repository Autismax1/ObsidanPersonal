---
tags:
  - brotato/mechanic
---
# Healing

[[Brotato]] › Healing · tips: [[Lifesteal vs HP regen]]

> [!summary] At a glance
> - **Lifesteal**: each hit has a lifesteal % chance to heal `1` HP (`2` while standing in a [[Doc Moth]] zone). Cooldown `0.1 s`, so max `10` HP/s. Damage doesn't matter.
> - **HP regen**: `1` HP every `5s / (1 + (regen − 1)/2.25)`, whether you hit anything or not. `10` regen = `1` HP/s, no cap.

^glance

## Lifesteal
- Example: a 5-damage hit and a 500-damage hit heal the same.
- Expected healing: `hits per second × lifesteal %`, capped at 10 HP/s.
- Counts every weapon hit, so fast weapons, multiple projectiles, bounces and piercing all add rolls.

| Hits per second | 10% lifesteal | 20% lifesteal | 40% lifesteal |
|---|---|---|---|
| 2 | 0.2 HP/s | 0.4 HP/s | 0.8 HP/s |
| 10 | 1 HP/s | 2 HP/s | 4 HP/s |
| 30 | 3 HP/s | 6 HP/s | 10 HP/s (cap) |

## HP regeneration
| HP regen | 1 | 5 | 10 | 15 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|---|
| Seconds per HP | 5.0 | 1.8 | 1.0 | 0.69 | 0.53 | 0.36 | 0.22 |
| HP per second | 0.2 | 0.56 | 1.0 | 1.44 | 1.89 | 2.78 | 4.56 |

- Grows in a straight line: every +2.25 regen adds 0.2 HP/s.
- 0 or negative regen: no regeneration at all.
- "Bonus HP regen below X% health" effects multiply the amount per tick.
- **No cap:** HP per second is `(regen + 1.25) / 11.25`, e.g. `9` HP/s at 100 regen, `18` at 200. Very short intervals still count every tick.
- [[Doc Moth]] zones add `+100%` each while below full HP, stacking.

## Torture
- [[Torture]] (max 1) replaces all other healing: while you have it, regen, lifesteal, fruit and every heal item do nothing.
- It heals its own value every second instead: `5` HP/s, cursed `6 → 11`. HP regen and Doc Moth don't change it.
- So Torture is only better when your other healing is below its value.

## Heal-on-event items
Each roll heals `1` HP, with no cooldown and no cap. Chances add up per copy.

| Item | Heals 1 HP when | Chance per copy (cursed) | Max copies | Best total |
|---|---|---|---|---|
| [[Cute Monkey]] | you pick up a material | `8%` (`9 → 17%`) | 13 | `100%` from 13 copies (6 at best cursed roll) |
| [[Goblet]] | you kill an enemy | `15%` (`17 → 32%`) | 3 | `45%`, cursed up to `96%` |
| [[Tentacle]] | you kill with a crit | `20%` (`22 → 42%`) | 5 | `100%` |
| [[Eldritch Figurine]] | you kill a mutant enemy | `50%` (`56 → 105%`) | 2 | `100%` |

- They scale with materials picked up or kills per second, so they can outheal the lifesteal cap of 10 HP/s in dense waves.
- Torture blocks them too.

## Other heal sources
| Source | Heals | Limit |
|---|---|---|
| [[Turret Healing]] | shoots you for `3` HP + `5%` Engineering about every `2s` (cursed heal `4 → 7`) | no copy limit, no cooldown; faster with structure attack speed ([[Structures and Pets]]) |
| [[Adrenaline]] | `5` HP (cursed `6 → 11`) on `50%` of your dodges | max 1; needs dodge |
| [[Potion]] | `+100%` HP regen while below `50%` HP (cursed threshold `56 → 90%`), plus `+3` regen | max 1 |
| [[Doc Moth]] | `+100%` HP regen per zone, lifesteal procs heal `2` | max 4 |
| [[Medical Gun]] | weapon lifesteal | the lifesteal cap of 10 HP/s |

Fruit healing per consumable: [[Lemonade]] `+1`, [[Weird Food]] `+2`, [[Jerky]] `+3` plus a heal over time; [[Alien Worm]], [[Lost Organ]] and [[Infected Skin]] `−1`, [[Predators Claw]] `−2`.

Healing Turret example: at `100` Engineering each turret heals `8` HP per `2s`, so `4` HP/s per turret. Torture blocks all of these.

## Characters that can't use one of them
See the table in [[Characters]] (banned item groups and banned meca stats). For example [[Golem]], [[Druid]] and [[Veteran]] lose lifesteal and regen items, and [[Vampire]] loses regen.
