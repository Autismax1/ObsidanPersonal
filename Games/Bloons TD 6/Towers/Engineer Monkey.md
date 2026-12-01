---
tags:
  - btd6/tower
  - btd6/tower/support
category: "Support"
cost: 350
cost_hard: 380
range: 40
damage: 1
pierce: 3
cooldown: 0.7
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Sentry Gun
  - Faster Engineering
  - Sprockets
  - Sentry Expert
  - Sentry Champion
path_2:
  - Larger Service Area
  - Deconstruction
  - Cleansing Foam
  - Overclock
  - Ultraboost
path_3:
  - Oversize Nails
  - Pin
  - Double Gun
  - Bloon Trap
  - XXXL Trap
paragon: "Master Builder"
---

# Engineer Monkey

[[Bloons TD 6]] › [[Towers]] · **Support** · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *Holds a trusty nail-gun to pop the Bloons. Can upgrade to create its own nail-shooting sentry turrets.*
> **Cost** **$350** · E $300 · H $380 · I $420 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 40 · **Damage** 1 · **Pierce** 3 · **Cooldown** 0.7s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Engineer Monkey.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 4-0-0 Sentry Expert | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✓ | — | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✓ | — | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | never on its own | [[Damage and Immunities#Help with Camo\|16 effects]] |

**Helps other towers**
- Camo, Lead: removes camo and lead from bloons it hits (permanently) (0-3-0 Cleansing Foam)

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $350 | $350 | 1 | 3 | 0.7 | 40 | ✗ | Lead, Frozen |
| **1-0-0** | Sentry Gun | $500 | $850 | 1 | 3 | 0.7 | 40 | ✗ | Lead, Frozen |
| **2-0-0** | Faster Engineering | $400 | $1,250 | 1 | 3 | 0.7 | 40 | ✗ | Lead, Frozen |
| **3-0-0** | Sprockets | $575 | $1,825 | 1 | 3 | 0.35 | 40 | ✗ | Lead, Frozen |
| **4-0-0** | Sentry Expert | $2,500 | $4,325 | 1 | 3 | 0.35 | 40 | ✗ | Lead, Frozen |
| **5-0-0** | Sentry Champion | $32,000 | $36,325 | 1 | 3 | 0.3 | 40 | ✗ | Lead, Frozen |
| **0-1-0** | Larger Service Area | $250 | $600 | 1 | 3 | 0.7 | 60 | ✗ | Lead, Frozen |
| **0-2-0** | Deconstruction | $350 | $950 | 1 | 3 | 0.7 | 60 | ✗ | Lead, Frozen |
| **0-3-0** | Cleansing Foam | $900 | $1,850 | 1 | 3 | 0.7 | 60 | ✗ | Lead, Frozen |
| **0-4-0** | Overclock | $13,500 | $15,350 | 1 | 15 | 0.7 | 60 | ✗ | Lead, Frozen |
| **0-5-0** | Ultraboost | $72,000 | $87,350 | 1 | 30 | 0.7 | 60 | ✗ | Lead, Frozen |
| **0-0-1** | Oversize Nails | $450 | $800 | 1 | 8 | 0.7 | 40 | ✗ | Lead |
| **0-0-2** | Pin | $220 | $1,020 | 1 | 8 | 0.7 | 40 | ✗ | Lead |
| **0-0-3** | Double Gun | $450 | $1,470 | 1 | 8 | 0.35 | 40 | ✗ | Lead |
| **0-0-4** | Bloon Trap | $3,600 | $5,070 | 1 | 8 | 0.35 | 40 | ✗ | Lead |
| **0-0-5** | XXXL Trap | $45,000 | $50,070 | 1 | 8 | 0.35 | 40 | ✗ | Lead |
| Paragon | Master Builder | $600,000 |  | 300 | 15 | 2 | 60 | ✓ | — |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Sentry Gun · $500
> ![[BTD6 Engineer Monkey 1-0-0.png|100]]
> *Creates temporary sentry guns and deploys them close to track anywhere in radius.*
> E $425 · H $540 · I $600 · XP 160 · total $850
>
> **Changes**
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> > - **Attack (Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 10s
> >     - **Projectile** pierce 1
> >       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> >         - **Tower (Sentry)** tower Sentry
> >       - **Lifetime** lasts 5s
> >   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36

> [!info]- 2 · Faster Engineering · $400
> ![[BTD6 Engineer Monkey 2-0-0.png|100]]
> *Increased efficiency allows the Engineer to produce sentries, foam and bloon traps more often.*
> E $340 · H $430 · I $480 · XP 550 · total $1,250
>
> **Changes**
> - cooldown -50% (10→5s)
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> > - **Attack (Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 5s
> >     - **Projectile** pierce 1
> >       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> >         - **Tower (Sentry)** tower Sentry
> >       - **Lifetime** lasts 5s
> >   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36

> [!info]- 3 · Sprockets · $575
> ![[BTD6 Engineer Monkey 3-0-0.png|100]]
> *Increases sentry gun and Engineer attack speed.*
> E $490 · H $620 · I $690 · XP 1,850 · total $1,825
>
> **Changes**
> - cooldown -50% (0.7→0.35s)
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.35s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> > - **Attack (Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 5s
> >     - **Projectile** pierce 1
> >       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> >         - **Tower (Sentry)** tower Sentry
> >       - **Lifetime** lasts 5s
> >   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36

> [!info]- 4 · Sentry Expert · $2,500
> ![[BTD6 Engineer Monkey 4-0-0.png|100]]
> *Sentries deploy with different damage types based on your need.*
> E $2,125 · H $2,700 · I $3,000 · XP 9,500 · total $4,325
>
> **Changes**
> - new Tower (SentryCrushing): tower SentryCrushing
> - new Tower (SentryBoom): tower SentryBoom
> - new Tower (SentryCold): tower SentryCold
> - new Tower (SentryEnergy): tower SentryEnergy
> - RandomPosition: ideal Distance Within Track +4 (36→40)
> - loses CreateTower
> - loses Tower (Sentry)
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.35s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> > - **Attack (Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 5s
> >     - **Projectile** pierce 1
> >         - **Tower (SentryCrushing)** tower SentryCrushing
> >         - **Tower (SentryBoom)** tower SentryBoom
> >         - **Tower (SentryCold)** tower SentryCold
> >         - **Tower (SentryEnergy)** tower SentryEnergy
> >       - **Lifetime** lasts 5s
> >   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 40

> [!info]- 5 · Sentry Champion · $32,000
> ![[BTD6 Engineer Monkey 5-0-0.png|100]]
> *Creates super-powerful but highly unstable sentries.*
> E $27,200 · H $34,560 · I $38,400 · XP 30,000 · total $36,325
>
> **Changes**
> - cooldown -14% (0.35→0.3s)
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (SentryParagon): tower SentryParagon
> - loses Tower (SentryCrushing)
> - loses Tower (SentryBoom)
> - loses Tower (SentryCold)
> - loses Tower (SentryEnergy)
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.3s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> > - **Attack (Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 5s
> >     - **Projectile** pierce 1
> >       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> >         - **Tower (SentryParagon)** tower SentryParagon
> >       - **Lifetime** lasts 5s
> >   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 40

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Larger Service Area · $250
> ![[BTD6 Engineer Monkey 0-1-0.png|100]]
> *Shoots further and deploys sentries in a much larger area. Sentries have longer range.*
> E $215 · H $270 · I $300 · XP 170 · total $600
>
> **Changes**
> - range +20 (40→60)
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s

> [!info]- 2 · Deconstruction · $350
> ![[BTD6 Engineer Monkey 0-2-0.png|100]]
> *Nail gun and Sentry shots do extra damage to MOAB-class and Fortified Bloons.*
> E $300 · H $380 · I $420 · XP 500 · total $950
>
> **Changes**
> - new Bonus damage (Fortified): +1 damage vs Fortified
> - new Bonus damage (Moabs): +1 damage vs Moabs
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **Bonus damage (Fortified)** +1 damage vs Fortified
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs

> [!info]- 3 · Cleansing Foam · $900
> ![[BTD6 Engineer Monkey 0-3-0.png|100]]
> *Sprays foam that removes Camo and Regrow and pops Lead Bloons.*
> E $765 · H $970 · I $1,080 · XP 2,000 · total $1,850
>
> **Changes**
> - new Attack (CleansingFoam): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 2s
> - new RandomTargetSpread: spread 4
> - new Projectile: pierce 1
> - new Splits into: fraction 1
> - new Projectile (Splat): pierce 10
> - new Lifetime: use Round Time yes · lasts 8.5s
> - new RemoveBloonModifiers: cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
> - new Lifetime: lasts 5s
> - new StartOfRoundRateBuff: modifier 0.25 · duration 1
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 3
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **Bonus damage (Fortified)** +1 damage vs Fortified
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs
> > - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 2s
> >     - **RandomTargetSpread** spread 4
> >     - **Projectile** pierce 1
> >       - **Splits into** fraction 1
> >         - **Projectile (Splat)** pierce 10
> >           - **Lifetime** use Round Time yes · lasts 8.5s
> >           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
> >       - **Lifetime** lasts 5s
> > - **StartOfRoundRateBuff** modifier 0.25 · duration 1

> [!info]- 4 · Overclock · $13,500
> ![[BTD6 Engineer Monkey 0-4-0.png|100]]
> *Overclock Ability: Target another tower to supercharge its attack speed for a short time.*
> E $11,475 · H $14,580 · I $16,200 · XP 14,000 · total $15,350
>
> **Changes**
> - pierce +12 (3→15)
> - speed +375 (375→750)
> - lifespan −0.12 (0.24→0.12)
> - Projectile (Splat): pierce +4 (10→14)
> - new Ability (Overclock): cooldown 45s
> - new Overclock: rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock4 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 0.75, 0.5
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 15
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 750 · lasts 0.12s
> >       - **Bonus damage (Fortified)** +1 damage vs Fortified
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs
> > - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 2s
> >     - **RandomTargetSpread** spread 4
> >     - **Projectile** pierce 1
> >       - **Splits into** fraction 1
> >         - **Projectile (Splat)** pierce 14
> >           - **Lifetime** use Round Time yes · lasts 8.5s
> >           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
> >       - **Lifetime** lasts 5s
> > - **StartOfRoundRateBuff** modifier 0.25 · duration 1
> > - **Ability (Overclock)** cooldown 45s
> >   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock4 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 0.75, 0.5

> [!info]- 5 · Ultraboost · $72,000
> ![[BTD6 Engineer Monkey 0-5-0.png|100]]
> *Ultra-Overclocked Monkeys gain a small but permanent boost every time they are overclocked.*
> E $61,200 · H $77,760 · I $86,400 · XP 35,000 · total $87,350
>
> **Changes**
> - pierce +15 (15→30)
> - Projectile (Splat): pierce +10 (14→24)
> - new Ability (Ultraboost): cooldown 35s
> - new Overclock: rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock5 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1
> - new OverclockPermanent: rate Modifier 0.96 · village Range Modifier 1.015 · max Stacks 10
> - loses Ability (Overclock)
> - loses Overclock
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 30
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 750 · lasts 0.12s
> >       - **Bonus damage (Fortified)** +1 damage vs Fortified
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs
> > - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 2s
> >     - **RandomTargetSpread** spread 4
> >     - **Projectile** pierce 1
> >       - **Splits into** fraction 1
> >         - **Projectile (Splat)** pierce 24
> >           - **Lifetime** use Round Time yes · lasts 8.5s
> >           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
> >       - **Lifetime** lasts 5s
> > - **StartOfRoundRateBuff** modifier 0.25 · duration 1
> > - **Ability (Ultraboost)** cooldown 35s
> >   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock5 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1
> >   - **OverclockPermanent** rate Modifier 0.96 · village Range Modifier 1.015 · max Stacks 10

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Oversize Nails · $450
> ![[BTD6 Engineer Monkey 0-0-1.png|100]]
> *Massivization allows nails to pop 8 Bloons at once, including frozen. Also increases Foam and Sentry effectiveness.*
> E $385 · H $485 · I $540 · XP 150 · total $800
>
> **Changes**
> - pierce +5 (3→8)
> - can't damage Lead
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 8
> >       - **Damage** damage 1 · can't damage Lead
> >       - **Travel** speed 375 · lasts 0.24s

> [!info]- 2 · Pin · $220
> ![[BTD6 Engineer Monkey 0-0-2.png|100]]
> *Pins Bloons in place for a short time when struck.*
> E $190 · H $235 · I $265 · XP 500 · total $1,020
>
> **Changes**
> - new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.7s
> >     - **Projectile** pierce 8
> >       - **Damage** damage 1 · can't damage Lead
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s

> [!info]- 3 · Double Gun · $450
> ![[BTD6 Engineer Monkey 0-0-3.png|100]]
> *Two guns for twice the fun.*
> E $385 · H $485 · I $540 · XP 1,800 · total $1,470
>
> **Changes**
> - cooldown -50% (0.7→0.35s)
> - new Emission: projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> - new ThrowMarkerOffset (Left): rotation 238.1
> - new ThrowMarkerOffset (Right): rotation 238.1
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.35s
> >     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> >       - **ThrowMarkerOffset (Left)** rotation 238.1
> >       - **ThrowMarkerOffset (Right)** rotation 238.1
> >     - **Projectile** pierce 8
> >       - **Damage** damage 1 · can't damage Lead
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
> >     - **ThrowMarkerOffset (Left)** rotation 238.1
> >     - **ThrowMarkerOffset (Right)** rotation 238.1

> [!info]- 4 · Bloon Trap · $3,600
> ![[BTD6 Engineer Monkey 0-0-4.png|100]]
> *Bloon trap captures Bloons until full. Select to empty full trap for cash.*
> E $3,060 · H $3,890 · I $4,320 · XP 11,000 · total $5,070
>
> **Changes**
> - new Attack (BloonTrap): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 12s
> - new Projectile (Collidable): pierce ∞
> - new FilterOutTag: tag Moabs · disable When Support Mutator IDs false
> - new Lifetime: rounds ∞ · use Round Time yes · lasts ∞s
> - new EatBloon: rbe Capacity 500 · rbe Cash Multiplier 2 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
> - new Projectile (Full): pierce 500
> - new Pickup: collect Radius 100
> - new Cash: min $1000 · max $1000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
> - new Lifetime: rounds ∞ · lasts 5s
> - new ArriveAtTarget: time To Take 0.9
> - new RemoveBloonModifiers: cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
> - new LimitProjectile: projectile Id Collidable · limit 1 · delay In Frames 167
> - new CloseTargetTrack: max Offset 4
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 40
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.35s
> >     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> >       - **ThrowMarkerOffset (Left)** rotation 238.1
> >       - **ThrowMarkerOffset (Right)** rotation 238.1
> >     - **Projectile** pierce 8
> >       - **Damage** damage 1 · can't damage Lead
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
> >     - **ThrowMarkerOffset (Left)** rotation 238.1
> >     - **ThrowMarkerOffset (Right)** rotation 238.1
> > - **Attack (BloonTrap)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 12s
> >     - **Projectile (Collidable)** pierce ∞
> >       - **FilterOutTag** tag Moabs · disable When Support Mutator IDs false
> >         - **FilterOutTag** tag Moabs · disable When Support Mutator IDs false
> >       - **Lifetime** rounds ∞ · use Round Time yes · lasts ∞s
> >       - **EatBloon** rbe Capacity 500 · rbe Cash Multiplier 2 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
> >         - **Projectile (Full)** pierce 500
> >           - **Pickup** collect Radius 100
> >           - **Cash** min $1000 · max $1000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
> >           - **Lifetime** rounds ∞ · lasts 5s
> >       - **ArriveAtTarget** time To Take 0.9
> >       - **RemoveBloonModifiers** cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
> >     - **LimitProjectile** projectile Id Collidable · limit 1 · delay In Frames 167
> >   - **CloseTargetTrack** max Offset 4

> [!info]- 5 · XXXL Trap · $45,000
> ![[BTD6 Engineer Monkey 0-0-5.png|100]]
> *Huge Bloon traps can trap some of the largest Bloons in them...*
> E $38,250 · H $48,600 · I $54,000 · XP 40,000 · total $50,070
>
> **Changes**
> - new CollectCreatedProjectile: projectile Id Collidable
> - new CollectCreatedProjectile #2: projectile Id Full
> - cooldown -62% (12→4.6s)
> - new Projectile (CollidableXXXL): pierce ∞
> - new FilterOutTag (CollidableXXXL): tag Bad · disable When Support Mutator IDs false
> - new FilterOutTag (CollidableXXXL) #2: tag Miniboss
> - new Lifetime: rounds ∞ · use Round Time yes · lasts ∞s
> - new EatBloon: rbe Capacity 10,000 · rbe Cash Multiplier 3 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
> - new Projectile (Full): pierce 10,000
> - new Pickup: collect Radius 100
> - new Cash: min $20,000 · max $20,000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
> - new Lifetime: rounds ∞ · lasts 5s
> - new ArriveAtTarget: time To Take 0.9
> - new RemoveBloonModifiers: cleanse Only If Damaged yes · bloon Tag Exclude List Bad
> - LimitProjectile: projectile Id Collidable → CollidableXXXL
> - LimitProjectile: delay In Frames −42 (167→125)
> - LimitProjectile: global For Player yes
> - loses Projectile (Collidable)
> - loses FilterOutTag
> - loses Lifetime
> - loses EatBloon
> - loses Projectile (Full)
> - loses Pickup
> - loses Cash
> - loses ArriveAtTarget
> - loses RemoveBloonModifiers
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 40
> > - **CollectCreatedProjectile** projectile Id Collidable
> > - **CollectCreatedProjectile #2** projectile Id Full
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.35s
> >     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> >       - **ThrowMarkerOffset (Left)** rotation 238.1
> >       - **ThrowMarkerOffset (Right)** rotation 238.1
> >     - **Projectile** pierce 8
> >       - **Damage** damage 1 · can't damage Lead
> >       - **Travel** speed 375 · lasts 0.24s
> >       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
> >     - **ThrowMarkerOffset (Left)** rotation 238.1
> >     - **ThrowMarkerOffset (Right)** rotation 238.1
> > - **Attack (BloonTrap)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 4.6s
> >     - **Projectile (CollidableXXXL)** pierce ∞
> >       - **FilterOutTag (CollidableXXXL)** tag Bad · disable When Support Mutator IDs false
> >       - **FilterOutTag (CollidableXXXL) #2** tag Miniboss
> >         - **FilterOutTag (CollidableXXXL)** tag Bad · disable When Support Mutator IDs false
> >         - **FilterOutTag (CollidableXXXL) #2** tag Miniboss
> >       - **Lifetime** rounds ∞ · use Round Time yes · lasts ∞s
> >       - **EatBloon** rbe Capacity 10,000 · rbe Cash Multiplier 3 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
> >         - **Projectile (Full)** pierce 10,000
> >           - **Pickup** collect Radius 100
> >           - **Cash** min $20,000 · max $20,000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
> >           - **Lifetime** rounds ∞ · lasts 5s
> >       - **ArriveAtTarget** time To Take 0.9
> >       - **RemoveBloonModifiers** cleanse Only If Damaged yes · bloon Tag Exclude List Bad
> >     - **LimitProjectile** projectile Id CollidableXXXL · limit 1 · delay In Frames 125 · global For Player yes
> >   - **CloseTargetTrack** max Offset 4

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Sentry Gun → Faster Engineering → Sprockets → Sentry Expert → Sentry Champion

| Tier | + Larger Service Area (x-1-0) | + Deconstruction (x-2-0) | + Oversize Nails (x-0-1) | + Pin (x-0-2) |
|---|---|---|---|---|
| **1** Sentry Gun | range +20 (40→60)<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **2** Faster Engineering | range +20 (40→60)<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **3** Sprockets | range +20 (40→60)<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (36→39.2) | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **4** Sentry Expert | range +20 (40→60)<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (40→43.2) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (40→43.2) | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **5** Sentry Champion | range +20 (40→60)<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (40→43.2) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RandomPosition: max Distance +20 (40→60)<br>RandomPosition: ideal Distance Within Track +3.2 (40→43.2) | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |

### Path 2 · Larger Service Area → Deconstruction → Cleansing Foam → Overclock → Ultraboost

| Tier | + Sentry Gun (1-x-0) | + Faster Engineering (2-x-0) | + Oversize Nails (0-x-1) | + Pin (0-x-2) |
|---|---|---|---|---|
| **1** Larger Service Area | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **2** Deconstruction | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | pierce +5 (3→8)<br>can't damage Lead | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s |
| **3** Cleansing Foam | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +3 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +4 more, see below* | pierce +5 (3→8)<br>can't damage Lead<br>Projectile (Splat): pierce +5 (10→15)<br>loses RandomTargetSpread | pierce +5 (3→8)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s<br>Projectile (Splat): pierce +5 (10→15)<br>new Slow: lasts 2s · multiplier 0.5<br>*… +2 more, see below* |
| **4** Overclock | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +3 more, see below* | pierce +5 (15→20)<br>can't damage Lead<br>Projectile (Splat): pierce +7 (14→21) | pierce +5 (15→20)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s<br>Projectile (Splat): pierce +7 (14→21)<br>new Slow: lasts 2s · multiplier 0.5<br>new SlowModifierForTag: tag Moabs · slow Id Slow · slow Multiplier 1 · prevent Mutation yes |
| **5** Ultraboost | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +3 more, see below* | pierce +5 (30→35)<br>can't damage Lead<br>Projectile (Splat): pierce +12 (24→36) | pierce +5 (30→35)<br>can't damage Lead<br>new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s<br>Projectile (Splat): pierce +12 (24→36)<br>new Slow: lasts 2s · multiplier 0.5<br>new SlowModifierForTag: tag Moabs · slow Id Slow · slow Multiplier 1 · prevent Mutation yes |

> [!abstract]- All changes of the long crosspaths · path 2
> **1-1-0** vs 0-1-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **2-1-0** vs 0-1-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **1-2-0** vs 0-2-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **2-2-0** vs 0-2-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **1-3-0** vs 0-3-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
> - loses RandomTargetSpread
>
> **2-3-0** vs 0-3-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
> - cooldown -50% (2→1s)
> - loses RandomTargetSpread
>
> **0-3-2** vs 0-3-0
> - pierce +5 (3→8)
> - can't damage Lead
> - new SlowOnPop: layers 1 · match Layers With Damage yes · lasts 1s
> - Projectile (Splat): pierce +5 (10→15)
> - new Slow: lasts 2s · multiplier 0.5
> - new SlowModifierForTag: tag Moabs · slow Id Slow · slow Multiplier 1 · prevent Mutation yes
> - loses RandomTargetSpread
>
> **1-4-0** vs 0-4-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **2-4-0** vs 0-4-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
> - cooldown -50% (2→1s)
>
> **1-5-0** vs 0-5-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
>
> **2-5-0** vs 0-5-0
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 60 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 39.2
> - cooldown -50% (2→1s)

### Path 3 · Oversize Nails → Pin → Double Gun → Bloon Trap → XXXL Trap

| Tier | + Sentry Gun (1-0-x) | + Faster Engineering (2-0-x) | + Larger Service Area (0-1-x) | + Deconstruction (0-2-x) |
|---|---|---|---|---|
| **1** Oversize Nails | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | range +20 (40→60) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs |
| **2** Pin | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | range +20 (40→60) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs |
| **3** Double Gun | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | range +20 (40→60) | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs |
| **4** Bloon Trap | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +4 more, see below* | range +20 (40→60)<br>loses CloseTargetTrack | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RemoveBloonModifiers: cleanse Fortified yes<br>loses CloseTargetTrack |
| **5** XXXL Trap | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 10s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +2 more, see below* | new Attack (Spawner): camo ✓ · attack Through Walls yes<br>new Weapon: cooldown 5s<br>new Projectile: pierce 1<br>new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes<br>new Tower (Sentry): tower Sentry<br>*… +4 more, see below* | range +20 (40→60)<br>loses CloseTargetTrack | range +20 (40→60)<br>new Bonus damage (Fortified): +1 damage vs Fortified<br>new Bonus damage (Moabs): +1 damage vs Moabs<br>RemoveBloonModifiers: cleanse Fortified yes<br>loses CloseTargetTrack |

> [!abstract]- All changes of the long crosspaths · path 3
> **1-0-1** vs 0-0-1
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **2-0-1** vs 0-0-1
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **1-0-2** vs 0-0-2
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **2-0-2** vs 0-0-2
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **1-0-3** vs 0-0-3
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **2-0-3** vs 0-0-3
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **1-0-4** vs 0-0-4
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **2-0-4** vs 0-0-4
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
> - cooldown -50% (12→6s)
> - LimitProjectile: delay In Frames −42 (167→125)
>
> **1-0-5** vs 0-0-5
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 10s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
>
> **2-0-5** vs 0-0-5
> - new Attack (Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 5s
> - new Projectile: pierce 1
> - new CreateTower: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
> - new Tower (Sentry): tower Sentry
> - new Lifetime: lasts 5s
> - new RandomPosition: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
> - cooldown -50% (4.6→2.3s)
> - LimitProjectile: delay In Frames −42 (125→83)

## Paragon

**Master Builder** · **$600,000** · E $510,000 · H $648,000 · I $720,000
*Monkey engineering developed to perfection. Can Overclock other Paragons, and creates three Mega Sentries that can build their own sentries.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 60
> - **RoundBasedAttackSpeed** max Weapon Attack Speed 0.15 · bonus Attack Speed Per Round Percent 0.3
> - **Attack (AttackNailgunR)** camo ✓
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 15
>       - **Damage** damage 300 · pops all types
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Attack (AttackNailgunBackR)** camo ✓
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 15
>       - **Damage** damage 300 · pops all types
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Attack (AttackNailgunBackL)** camo ✓
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 15
>       - **Damage** damage 300 · pops all types
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Ability (SentryParagonSpawner)** cooldown 20s
>     - **Attack (Spawner)** camo ✓ · range 60 · attack Through Walls yes
>       - **Weapon** cooldown 99,999s
>         - **Projectile** pierce 1
>           - **Lifetime** lasts 5s
>         - **CreateSequencedTypedTowerCurrentIndex** only Allow One Tower Per Type yes · projectile Displays daf41a57527bcf44a8f5f6d738863dc2, b6f0d0b1d7e374d49b79fe819ab03ec6, f08daa81ee5aa8d4c98327a9260f99ca
>           - **Tower (SentryParagonGreen)** tower SentryParagonGreen
>           - **Tower (SentryParagonRed)** tower SentryParagonRed
>           - **Tower (SentryParagonBlue)** tower SentryParagonBlue
> - **Ability (Paragon Overclock)** cooldown 60s
>   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.15 · mutator Save Id OverclockParagon · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1 · paragon Duration Multiplier 0.25 · is Paragon Mode yes · paragon Zone Range 30 · paragon Zone Lifespan Frames 1800
