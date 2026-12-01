---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 17500
health_t5: 3000000
elite_health_t1: 43000
elite_health_t5: 35000000
speed: 1
---

# Blastapopoulos

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Blastapopoulos has Purple Bloon properties, and Monkey Towers and Heroes suffer from reduced range and slower ability cooldowns during the fight.
> At each Skull Blastapopoulos heats up and spews out Fireballs and Pyroclastic Rocks. Fireballs will target Towers and Heroes with pools of magma that prevent selling and ability cooldowns, and reduce tower range and attack speed even more. Pyroclastic Rocks land in a circle, blocking line of sight until they expire.
> Most projectile hits heat up Blastapopoulos, with fire, plasma, and lasers increasing heat even more, so use those at your own risk! Or you could use some Ice attacks to cool Blastapopoulos down! When the heat bar is completely filled, Blastapopoulos explodes in rage, briefly stunning all Monkeys and increasing ability cooldowns. The leftover heat causes most projectiles to burn up faster than normal.
> Blastapopoulos passively burns off Sticky Bomb and other damaging effects applied to them, reducing the length of damage over time.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 17,500 | 1 | 43,000 | 1 |
| 2 | 65,000 | 1.05 | 270,000 | 1.05 |
| 3 | 300,000 | 1.1 | 1,700,000 | 1.1 |
| 4 | 650,000 | 1.15 | 7,000,000 | 1.15 |
| 5 | 3,000,000 | 1.25 | 35,000,000 | 1.25 |

## Tier 1 behaviour

- **Boss** bloon Properties 8 · max Health 17500 · layer Number 1 · speed 1
- **RangeReductionZone** range Multiplier -0.08
- **AbilityCooldownZone** multiplier -0.1
- **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
- **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 1.5 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
- **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30441 · expire Effect Duration 0.5 · prop Scale 2
- **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 1750 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 15 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 4 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
- **AddHeatAction** heat Percent 0.25
- **WaitForSecondsAction** delay Time 2
- **SetSpeedPercentAction #2** revert yes
- **TimeTrigger** every 2
- **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
- **SetInvulnerableAction** set yes

### Tier 2 vs 1
- **Boss**: max Health 17500 → max Health 65000 · speed 1 → speed 1.05
- **AbilityCooldownZone**: multiplier -0.1 → multiplier -0.15
- **OverheatTrigger**: max Heat Level 1750 → max Heat Level 6500 · ice Heat Reduction 15 → ice Heat Reduction 30 · ability Cooldown Heat Modifier 4 → ability Cooldown Heat Modifier 15

### Tier 3 vs 2
- **Boss**: max Health 65000 → max Health 300000 · speed 1.05 → speed 1.1
- **AbilityCooldownZone**: multiplier -0.15 → multiplier -0.2
- **OverheatTrigger**: max Heat Level 6500 → max Heat Level 30000 · ice Heat Reduction 30 → ice Heat Reduction 60 · ability Cooldown Heat Modifier 15 → ability Cooldown Heat Modifier 75

### Tier 4 vs 3
- **Boss**: max Health 300000 → max Health 650000 · speed 1.1 → speed 1.15
- **AbilityCooldownZone**: multiplier -0.2 → multiplier -0.25
- **FireballAction**: stun Duration 1.5 → stun Duration 2
- **OverheatTrigger**: max Heat Level 30000 → max Heat Level 65000 · ice Heat Reduction 60 → ice Heat Reduction 90 · ability Cooldown Heat Modifier 75 → ability Cooldown Heat Modifier 150

### Tier 5 vs 4
- **Boss**: max Health 650000 → max Health 3000000 · speed 1.15 → speed 1.25
- **AbilityCooldownZone**: multiplier -0.25 → multiplier -0.3
- **OverheatTrigger**: max Heat Level 65000 → max Heat Level 300000 · ice Heat Reduction 90 → ice Heat Reduction 120 · ability Cooldown Heat Modifier 150 → ability Cooldown Heat Modifier 750

## Elite vs normal (tier 1)
- **Boss**: max Health 17500 → max Health 43000
- **HealthPercentTrigger**: percentage Values 0.8, 0.6, 0.4, 0.2 → percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
- **FireballAction**: stun Duration 1.5 → stun Duration 2
- **CreatePropsOnBloonAction**: rock Circle Radius 65 → rock Circle Radius 60 · rock Amount 6 → rock Amount 8
- **OverheatTrigger**: ability Cooldown Addition 10 → ability Cooldown Addition 15
