---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 2512500
elite_health_t1: 41800
elite_health_t5: 33500000
speed: 3.5999999046325684
---

# Vortex

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Vortex moves like lightning and speeds other Bloons along!
> When each health bar skull is reached, Vortex shields itself and sends out a shockwave that stuns nearby Towers before retreating up the track.
> Vortex emits a regular storm pulse, destroying projectiles, including any non-Powers on the track.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 20,000 | 3.6 | 41,800 | 3.75 |
| 2 | 62,800 | 3.6 | 251,000 | 4.05 |
| 3 | 294,000 | 3.9 | 1,675,000 | 4.5 |
| 4 | 628,000 | 4.05 | 6,700,000 | 4.65 |
| 5 | 2,512,500 | 4.2 | 33,500,000 | 4.8 |

## Tier 1 behaviour

- **Boss** max Health 20000 · layer Number 1 · speed 3.6
- **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
- **SetInvulnerableAction** set yes
- **StunTowersInRadiusAction** stun Duration 16 · paragon Stun Time Multiplier 1 · block Tower Selling yes
- **SetSpeedPercentAction** time 0.5 · distance -100
- **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
- **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
- **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
- **TimeTrigger** every 5
- **WaitForSecondsAction** delay Time 0.5

### Tier 2 vs 1
- **Boss**: max Health 20000 → max Health 62800
- **StunTowersInRadiusAction**: stun Duration 16 → stun Duration 19

### Tier 3 vs 2
- **Boss**: max Health 62800 → max Health 294000 · speed 3.6 → speed 3.9
- **StunTowersInRadiusAction**: stun Duration 19 → stun Duration 21

### Tier 4 vs 3
- **Boss**: max Health 294000 → max Health 628000 · speed 3.9 → speed 4.05
- **StunTowersInRadiusAction**: stun Duration 21 → stun Duration 24

### Tier 5 vs 4
- **Boss**: max Health 628000 → max Health 2512500 · speed 4.05 → speed 4.2
- **StunTowersInRadiusAction**: stun Duration 24 → stun Duration 27
- **ReflectProjectilesInRadiusAction**: reflection Damper 0.6 → reflection Damper 0.5

## Elite vs normal (tier 1)
- **Boss**: max Health 20000 → max Health 41800 · speed 3.6 → speed 3.75
- **HealthPercentTrigger**: percentage Values 0.75, 0.5, 0.25 → percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
- **StunTowersInRadiusAction**: stun Duration 16 → stun Duration 18
