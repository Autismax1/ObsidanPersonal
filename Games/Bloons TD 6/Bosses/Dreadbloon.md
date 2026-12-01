---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 7500
health_t5: 1000000
elite_health_t1: 15000
elite_health_t5: 12500000
speed: 1.25
---

# Dreadbloon

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Dreadbloon has Lead properties and reduces all incoming damage by 1.
> When each skull is reached, Dreadbloon grows a Ceramic Armor Shell and Dreadrock Bloons will begin spawning at the start of the track.
> When Dreadbloon appears, it is immune to Primary towers. At each skull, this immunity changes to a different tower type: Military, Magic, Support.
> Dreadrock Bloons and the Ceramic Armor Shell also have these immunities.
> Dreadrock Bloons have a Strong taunt, be careful what your towers are targeting!

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 7,500 | 1.25 | 15,000 | 1.25 |
| 2 | 25,000 | 1.3 | 90,000 | 1.3 |
| 3 | 120,000 | 1.4 | 650,000 | 1.4 |
| 4 | 260,000 | 1.5 | 2,625,000 | 1.5 |
| 5 | 1,000,000 | 1.6 | 12,500,000 | 1.6 |

## Tier 1 behaviour

- **Boss** bloon Properties 1 · max Health 7500 · layer Number 1 · speed 1.25
- **GenerateArmourAction** amount 3750 · speed Multiplier 0.3
- **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
- **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
- **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard1 · time Between Spawns 4 · inherit Immunity From Parent yes · initial Spawn Pack Size 5

### Tier 2 vs 1
- **Boss**: max Health 7500 → max Health 25000 · speed 1.25 → speed 1.3
- new **DamageReduction**: amount 1
- **GenerateArmourAction**: amount 3750 → amount 12500
- **SpawnBloonsUntilArmourBreaksAction**: bloon Type DreadRockBloonStandard1 → bloon Type DreadRockBloonStandard2 · time Between Spawns 4 → time Between Spawns 3 · initial Spawn Pack Size 5 → initial Spawn Pack Size 7

### Tier 3 vs 2
- **Boss**: max Health 25000 → max Health 120000 · speed 1.3 → speed 1.4
- **GenerateArmourAction**: amount 12500 → amount 60000
- **SpawnBloonsUntilArmourBreaksAction**: bloon Type DreadRockBloonStandard2 → bloon Type DreadRockBloonStandard3 · initial Spawn Pack Size 7 → initial Spawn Pack Size 10

### Tier 4 vs 3
- **Boss**: max Health 120000 → max Health 260000 · speed 1.4 → speed 1.5
- **GenerateArmourAction**: amount 60000 → amount 130000
- **SpawnBloonsUntilArmourBreaksAction**: bloon Type DreadRockBloonStandard3 → bloon Type DreadRockBloonStandard4 · time Between Spawns 3 → time Between Spawns 2.5 · initial Spawn Pack Size 10 → initial Spawn Pack Size 14

### Tier 5 vs 4
- **Boss**: max Health 260000 → max Health 1000000 · speed 1.5 → speed 1.6
- **GenerateArmourAction**: amount 130000 → amount 500000
- **SpawnBloonsUntilArmourBreaksAction**: bloon Type DreadRockBloonStandard4 → bloon Type DreadRockBloonStandard5 · time Between Spawns 2.5 → time Between Spawns 2 · initial Spawn Pack Size 14 → initial Spawn Pack Size 19

## Elite vs normal (tier 1)
- **Boss**: max Health 7500 → max Health 15000
- new **DamageReduction**: amount 1
- **HealthPercentTrigger**: percentage Values 0.75, 0.5, 0.25 → percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
- **GenerateArmourAction**: amount 3750 → amount 5250 · speed Multiplier 0.3 → speed Multiplier 0.35
- **ApplyTowerSetImmunity**: immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8 → immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
- **SpawnBloonsUntilArmourBreaksAction**: bloon Type DreadRockBloonStandard1 → bloon Type DreadRockBloonElite1 · time Between Spawns 4 → time Between Spawns 3
