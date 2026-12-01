---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 9500
health_t5: 1450000
elite_health_t1: 19000
elite_health_t5: 15500000
speed: 0.800000011920929
---

# Phayze

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Phayze has the Camo property and a Reality Shield that increases its speed while the Shield is active.
> When each skull is reached, Phayze rebuilds the Reality Shield and warps forward, opening a tear in the fabric of reality allowing Bloons to spawn further along the track.
> Skulls also trigger a slow aura around Phayze, reducing the attack speed of all Monkey Towers.
> Phayze triggers Radar Jam every 24 seconds, disabling Camo-seeing buffs as well as restoring its Camo property if it has been stripped.
> Radar Jam also pulls Bloons to Phayze's location and grants them the Camo property.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 9,500 | 0.8 | 19,000 | 0.8 |
| 2 | 35,000 | 0.8 | 110,000 | 0.8 |
| 3 | 160,000 | 0.8 | 770,000 | 0.8 |
| 4 | 350,000 | 0.8 | 3,100,000 | 0.8 |
| 5 | 1,450,000 | 0.8 | 15,500,000 | 0.8 |

## Tier 1 behaviour

- **Boss** max Health 9500 · layer Number 1 · speed 0.8
- **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
- **RedirectBloonSpawnAction** duration 9999 · rounds 9999
- **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
- **GenerateShieldAction** amount 2375
- **WaitForSecondsAction** delay Time 2
- **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.3 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
- **TimeTrigger** every 24 · trigger Immediately yes
- **PhayzeTimerAction #2** restore yes
- **WaitForSecondsAction #2** delay Time 12
- **SetInvulnerableAction** set yes
- **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
- **TimeTrigger #2** every 24

### Tier 2 vs 1
- **Boss**: max Health 9500 → max Health 35000
- **GenerateShieldAction**: amount 2375 → amount 8750
- **PhayzeBehavior**: shield Speed Boost 1.3 → shield Speed Boost 1.35

### Tier 3 vs 2
- **Boss**: max Health 35000 → max Health 160000
- **GenerateShieldAction**: amount 8750 → amount 40000
- **PhayzeBehavior**: shield Speed Boost 1.35 → shield Speed Boost 1.4

### Tier 4 vs 3
- **Boss**: max Health 160000 → max Health 350000
- **GenerateShieldAction**: amount 40000 → amount 87500
- **PhayzeBehavior**: shield Speed Boost 1.4 → shield Speed Boost 1.45

### Tier 5 vs 4
- **Boss**: max Health 350000 → max Health 1450000
- **GenerateShieldAction**: amount 87500 → amount 362500
- **PhayzeBehavior**: shield Speed Boost 1.45 → shield Speed Boost 1.5

## Elite vs normal (tier 1)
- **Boss**: max Health 9500 → max Health 19000
- **HealthPercentTrigger**: percentage Values 0.75, 0.5, 0.25 → percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
- **GenerateShieldAction**: amount 2375 → amount 4750
- **PhayzeBehavior**: power Levels 1.1, 1.15, 1.2 → power Levels 1.1, 1.15, 1.2, 1.25, 1.3 · shield Speed Boost 1.3 → shield Speed Boost 1.45
