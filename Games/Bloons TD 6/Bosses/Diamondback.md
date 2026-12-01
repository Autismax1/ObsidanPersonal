---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 3800000
elite_health_t1: 95000
elite_health_t5: 65000000
speed: 2
---

# Diamondback

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

> [!summary] In-game description
> Diamondback has multiple segments and regularly spits Bloons forwards on the track.
> Diamondback's head blocks projectiles from piercing through to its body.
> The Rattle Tail is shielded from damage, break through the shield to stun and debuff Diamondback temporarily!
> Diamondback releases Diamond Bloons that only take 1 damage at a time.
> When each skull is reached, Diamondback sheds a middle segment, spawns many Bloons and regenerates the Rattle Tail shield.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 20,000 | 2 | 95,000 | 2 |
| 2 | 95,000 | 2 | 550,000 | 2 |
| 3 | 444,000 | 2 | 4,000,000 | 2 |
| 4 | 900,000 | 2 | 15,000,000 | 2 |
| 5 | 3,800,000 | 2 | 65,000,000 | 2 |

**Other parts in the data**: DiamondbackDiamondBloon, DiamondbackHead, DiamondbackMiddle, DiamondbackTail

## Tier 1 behaviour

- **Boss** is Invulnerable yes · max Health 20000 · layer Number 1 · speed 2
- **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead1 · middle Segment Bloon Id DiamondbackMiddle1 · tail Segment Bloon Id DiamondbackTail1 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
- **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
- **SpawnBloonsAction** bloon Type Blue · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
- **SpawnBloonsAction #2** bloon Type Yellow · spawn Count 8 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
- **SpawnBloonsAction #3** bloon Type Zebra · spawn Count 8 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
- **SpawnBloonsAction #4** bloon Type CeramicFortified · spawn Count 1 · spawn Over Time 2 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

### Tier 2 vs 1
- **Boss**: max Health 20000 → max Health 95000
- **DiamondbackBehavior**: head Segment Bloon Id DiamondbackHead1 → head Segment Bloon Id DiamondbackHead2 · middle Segment Bloon Id DiamondbackMiddle1 → middle Segment Bloon Id DiamondbackMiddle2 · tail Segment Bloon Id DiamondbackTail1 → tail Segment Bloon Id DiamondbackTail2
- **SpawnBloonsAction**: bloon Type Blue → bloon Type Zebra · spawn Count 10 → spawn Count 4
- **SpawnBloonsAction #2**: bloon Type Yellow → bloon Type Rainbow · spawn Count 8 → spawn Count 2
- **SpawnBloonsAction #3**: spawn Count 8 → spawn Count 10
- **SpawnBloonsAction #4**: spawn Count 1 → spawn Count 3 · spawn Dist Ahead 20 → spawn Dist Ahead 10

### Tier 3 vs 2
- **Boss**: max Health 95000 → max Health 444000
- **DiamondbackBehavior**: head Segment Bloon Id DiamondbackHead2 → head Segment Bloon Id DiamondbackHead3 · middle Segment Bloon Id DiamondbackMiddle2 → middle Segment Bloon Id DiamondbackMiddle3 · tail Segment Bloon Id DiamondbackTail2 → tail Segment Bloon Id DiamondbackTail3
- **SpawnBloonsAction**: bloon Type Zebra → bloon Type Rainbow · spawn Count 4 → spawn Count 5
- **SpawnBloonsAction #2**: bloon Type Rainbow → bloon Type CeramicFortified
- **SpawnBloonsAction #3**: bloon Type Zebra → bloon Type Rainbow · spawn Count 10 → spawn Count 15
- **SpawnBloonsAction #4**: spawn Count 3 → spawn Count 5 · spawn Dist Ahead 10 → spawn Dist Ahead 20

### Tier 4 vs 3
- **Boss**: max Health 444000 → max Health 900000
- **DiamondbackBehavior**: head Segment Bloon Id DiamondbackHead3 → head Segment Bloon Id DiamondbackHead4 · middle Segment Bloon Id DiamondbackMiddle3 → middle Segment Bloon Id DiamondbackMiddle4 · tail Segment Bloon Id DiamondbackTail3 → tail Segment Bloon Id DiamondbackTail4
- **SpawnBloonsAction**: bloon Type Rainbow → bloon Type Ceramic
- **SpawnBloonsAction #2**: spawn Count 2 → spawn Count 3
- **SpawnBloonsAction #3**: bloon Type Rainbow → bloon Type CeramicFortified · spawn Count 15 → spawn Count 8
- **SpawnBloonsAction #4**: bloon Type CeramicFortified → bloon Type Moab

### Tier 5 vs 4
- **Boss**: max Health 900000 → max Health 3800000
- **DiamondbackBehavior**: head Segment Bloon Id DiamondbackHead4 → head Segment Bloon Id DiamondbackHead5 · middle Segment Bloon Id DiamondbackMiddle4 → middle Segment Bloon Id DiamondbackMiddle5 · tail Segment Bloon Id DiamondbackTail4 → tail Segment Bloon Id DiamondbackTail5
- **SpawnBloonsAction**: spawn Count 5 → spawn Count 15
- **SpawnBloonsAction #2**: bloon Type CeramicFortified → bloon Type DiamondbackDiamondBloon5 · spawn Count 3 → spawn Count 5
- **SpawnBloonsAction #3**: bloon Type CeramicFortified → bloon Type Moab · spawn Count 8 → spawn Count 10
- **SpawnBloonsAction #4**: bloon Type Moab → bloon Type DiamondbackDiamondBloon5 · spawn Count 5 → spawn Count 3

## Elite vs normal (tier 1)
- **Boss**: max Health 20000 → max Health 95000
- **DiamondbackBehavior**: head Segment Bloon Id DiamondbackHead1 → head Segment Bloon Id DiamondbackHeadElite1 · middle Segment Bloon Id DiamondbackMiddle1 → middle Segment Bloon Id DiamondbackMiddleElite1 · tail Segment Bloon Id DiamondbackTail1 → tail Segment Bloon Id DiamondbackTailElite1 · num Of Middle Segments 5 → num Of Middle Segments 7
- **HealthPercentTrigger**: percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667 → percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
- **SpawnBloonsAction**: bloon Type Blue → bloon Type Moab · spawn Count 10 → spawn Count 5
- **SpawnBloonsAction #2**: bloon Type Yellow → bloon Type DiamondbackDiamondBloonElite1 · spawn Count 8 → spawn Count 2 · spawn Over Time 0.5 → spawn Over Time 3
- **SpawnBloonsAction #3**: bloon Type Zebra → bloon Type Bfb · spawn Count 8 → spawn Count 10
- **SpawnBloonsAction #4**: bloon Type CeramicFortified → bloon Type DiamondbackDiamondBloonElite1 · spawn Count 1 → spawn Count 2 · spawn Over Time 2 → spawn Over Time 0.5
