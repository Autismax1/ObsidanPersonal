---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 3000000
elite_health_t1: 50000
elite_health_t5: 40000000
speed: 1.25
---

# Bloonarius

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Sludge-dwelling Bloonarius spews Bloons as it takes damage.
> When each skull on its health bar is reached, Bloonarius disgorges massive Bloon clusters onto the track.
> Bloonarius' sludge infused husk makes it slow but extremely tough.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 20,000 | 1.25 | 50,000 | 1.25 |
| 2 | 75,000 | 1.25 | 300,000 | 1.25 |
| 3 | 350,000 | 1.25 | 2,000,000 | 1.25 |
| 4 | 750,000 | 1.5 | 8,000,000 | 1.5 |
| 5 | 3,000,000 | 1.5 | 40,000,000 | 1.5 |

## Tier 1 behaviour

- **Boss** max Health 20000 · layer Number 1 · speed 1.25
- **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
- **SpawnBloonsAction** bloon Type Ceramic · spawn Count 30 · spawn Over Time 0.02 · spawn Dist Ahead 45 · invulnerable While Animating yes
- **SpawnBloonsAction #2** bloon Type Green · spawn Count 30 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
- **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
- **SpawnBloonsAction #3** bloon Type Green · spawn Count 8 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

### Tier 2 vs 1
- **Boss**: max Health 20000 → max Health 75000
- **SpawnBloonsAction**: spawn Count 30 → spawn Count 60
- **SpawnBloonsAction #2**: bloon Type Green → bloon Type Yellow · spawn Count 30 → spawn Count 60
- **SpawnBloonsAction #3**: bloon Type Green → bloon Type Yellow · spawn Count 8 → spawn Count 15

### Tier 3 vs 2
- **Boss**: max Health 75000 → max Health 350000
- **SpawnBloonsAction**: bloon Type Ceramic → bloon Type Moab · spawn Count 60 → spawn Count 6 · spawn Over Time 0.02 → spawn Over Time 0.5
- **SpawnBloonsAction #2**: bloon Type Yellow → bloon Type Pink · spawn Count 60 → spawn Count 100
- **SpawnBloonsAction #3**: bloon Type Yellow → bloon Type Pink · spawn Count 15 → spawn Count 25

### Tier 4 vs 3
- **Boss**: max Health 350000 → max Health 750000 · speed 1.25 → speed 1.5
- **SpawnBloonsAction**: bloon Type Moab → bloon Type Zomg · spawn Count 6 → spawn Count 10
- **SpawnBloonsAction #2**: bloon Type Pink → bloon Type Zebra · spawn Count 100 → spawn Count 60
- **SpawnBloonsAction #3**: bloon Type Pink → bloon Type Zebra · spawn Count 25 → spawn Count 15

### Tier 5 vs 4
- **Boss**: max Health 750000 → max Health 3000000
- **SpawnBloonsAction**: bloon Type Zomg → bloon Type Bad · spawn Count 10 → spawn Count 1 · spawn Over Time 0.5 → spawn Over Time 0.02
- **SpawnBloonsAction #2**: bloon Type Zebra → bloon Type Rainbow · spawn Count 60 → spawn Count 100
- **SpawnBloonsAction #3**: bloon Type Zebra → bloon Type Rainbow · spawn Count 15 → spawn Count 25

## Elite vs normal (tier 1)
- **Boss**: max Health 20000 → max Health 50000
- **HealthPercentTrigger**: percentage Values 0.75, 0.5, 0.25 → percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
- **SpawnBloonsAction**: spawn Count 30 → spawn Count 70
- **SpawnBloonsAction #2**: bloon Type Green → bloon Type Pink · spawn Count 30 → spawn Count 40
- **SpawnBloonsAction #3**: bloon Type Green → bloon Type Pink · spawn Count 8 → spawn Count 10
