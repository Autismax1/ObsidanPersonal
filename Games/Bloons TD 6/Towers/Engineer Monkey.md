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

> [!summary] At a glance
> *Holds a trusty nail-gun to pop the Bloons. Can upgrade to create its own nail-shooting sentry turrets.*
> **Cost** **$350** · E $300 · H $380 · I $420 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 40 · **Damage** 1 · **Pierce** 3 · **Cooldown** 0.7s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 40
- **Attack** camo ✗
  - **Weapon** cooldown 0.7s
    - **Projectile** pierce 3
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 375 · lasts 0.24s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Sentry Gun $500 → Faster Engineering $400 → Sprockets $575 → Sentry Expert $2,500 → Sentry Champion $32,000
  total for 500: $36,325
- **Path 2** Larger Service Area $250 → Deconstruction $350 → Cleansing Foam $900 → Overclock $13,500 → Ultraboost $72,000
  total for 050: $87,350
- **Path 3** Oversize Nails $450 → Pin $220 → Double Gun $450 → Bloon Trap $3,600 → XXXL Trap $45,000
  total for 005: $50,070
- **Paragon** [[#Paragon|Master Builder]] $600,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Sentry Gun**
**$500** · E $425 · H $540 · I $600
Total $850 · XP to unlock 160
*Creates temporary sentry guns and deploys them close to track anywhere in radius.*
%% col-break:68 %%
**Changes** (100)
- new **Attack (Spawner)**: camo ✓ · attack Through Walls yes
- new **Attack (Spawner) › Weapon**: cooldown 10s
- new **Attack (Spawner) › Weapon › Projectile**: pierce 1
- new **Attack (Spawner) › Weapon › Projectile › CreateTower**: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
- new **Attack (Spawner) › Weapon › Projectile › CreateTower › Tower (Sentry)**: tower Sentry
- new **Attack (Spawner) › Weapon › Projectile › Lifetime**: lasts 5s
- new **Attack (Spawner) › RandomPosition**: min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Faster Engineering**
**$400** · E $340 · H $430 · I $480
Total $1,250 · XP to unlock 550
*Increased efficiency allows the Engineer to produce sentries, foam and bloon traps more often.*
%% col-break:68 %%
**Changes** (200)
- **Attack (Spawner) › Weapon**: cooldown 10s → cooldown 5s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Sprockets**
**$575** · E $490 · H $620 · I $690
Total $1,825 · XP to unlock 1,850
*Increases sentry gun and Engineer attack speed.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon**: cooldown 0.7s → cooldown 0.35s

> [!abstract]- Full stats at 300
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.35s
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 375 · lasts 0.24s
> - **Attack (Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 5s
>     - **Projectile** pierce 1
>       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
>         - **Tower (Sentry)** tower Sentry
>       - **Lifetime** lasts 5s
>   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Sentry Expert**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $4,325 · XP to unlock 9,500
*Sentries deploy with different damage types based on your need.*
%% col-break:68 %%
**Changes** (400)
- new **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryCrushing)**: tower SentryCrushing
- new **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryBoom)**: tower SentryBoom
- new **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryCold)**: tower SentryCold
- new **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryEnergy)**: tower SentryEnergy
- **Attack (Spawner) › RandomPosition**: ideal Distance Within Track 36 → ideal Distance Within Track 40
- removed **Attack (Spawner) › Weapon › Projectile › CreateTower**
- removed **Attack (Spawner) › Weapon › Projectile › CreateTower › Tower (Sentry)**

> [!abstract]- Full stats at 400
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.35s
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 375 · lasts 0.24s
> - **Attack (Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 5s
>     - **Projectile** pierce 1
>         - **Tower (SentryCrushing)** tower SentryCrushing
>         - **Tower (SentryBoom)** tower SentryBoom
>         - **Tower (SentryCold)** tower SentryCold
>         - **Tower (SentryEnergy)** tower SentryEnergy
>       - **Lifetime** lasts 5s
>   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Sentry Champion**
**$32,000** · E $27,200 · H $34,560 · I $38,400
Total $36,325 · XP to unlock 30,000
*Creates super-powerful but highly unstable sentries.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon**: cooldown 0.35s → cooldown 0.3s
- new **Attack (Spawner) › Weapon › Projectile › CreateTower**: position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
- new **Attack (Spawner) › Weapon › Projectile › CreateTower › Tower (SentryParagon)**: tower SentryParagon
- removed **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryCrushing)**
- removed **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryBoom)**
- removed **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryCold)**
- removed **Attack (Spawner) › Weapon › Projectile › CreateTypedTower › Tower (SentryEnergy)**

> [!abstract]- Full stats at 500
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.3s
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 375 · lasts 0.24s
> - **Attack (Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 5s
>     - **Projectile** pierce 1
>       - **CreateTower** position At Target yes · use Projectile Rotation yes · use Parent Target Priority yes
>         - **Tower (SentryParagon)** tower SentryParagon
>       - **Lifetime** lasts 5s
>   - **RandomPosition** min Distance 8 · max Distance 40 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 40
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Larger Service Area**
**$250** · E $215 · H $270 · I $300
Total $600 · XP to unlock 170
*Shoots further and deploys sentries in a much larger area. Sentries have longer range.*
%% col-break:68 %%
**Changes** (010)
- **Tower**: range 40 → range 60
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Deconstruction**
**$350** · E $300 · H $380 · I $420
Total $950 · XP to unlock 500
*Nail gun and Sentry shots do extra damage to MOAB-class and Fortified Bloons.*
%% col-break:68 %%
**Changes** (020)
- new **Attack › Weapon › Projectile › Bonus damage (Fortified)**: +1 damage vs Fortified
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +1 damage vs Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Cleansing Foam**
**$900** · E $765 · H $970 · I $1,080
Total $1,850 · XP to unlock 2,000
*Sprays foam that removes Camo and Regrow and pops Lead Bloons.*
%% col-break:68 %%
**Changes** (030)
- new **Attack (CleansingFoam)**: camo ✓ · attack Through Walls yes
- new **Attack (CleansingFoam) › Weapon**: cooldown 2s
- new **Attack (CleansingFoam) › Weapon › RandomTargetSpread**: spread 4
- new **Attack (CleansingFoam) › Weapon › Projectile**: pierce 1
- new **Attack (CleansingFoam) › Weapon › Projectile › Splits into**: fraction 1
- new **Attack (CleansingFoam) › Weapon › Projectile › Splits into › Projectile (Splat)**: pierce 10
- new **Attack (CleansingFoam) › Weapon › Projectile › Splits into › Projectile (Splat) › Lifetime**: use Round Time yes · lasts 8.5s
- new **Attack (CleansingFoam) › Weapon › Projectile › Splits into › Projectile (Splat) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
- new **Attack (CleansingFoam) › Weapon › Projectile › Lifetime**: lasts 5s
- new **StartOfRoundRateBuff**: modifier 0.25 · duration 1

> [!abstract]- Full stats at 030
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.7s
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 375 · lasts 0.24s
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
> - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 4
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Splat)** pierce 10
>           - **Lifetime** use Round Time yes · lasts 8.5s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
>       - **Lifetime** lasts 5s
> - **StartOfRoundRateBuff** modifier 0.25 · duration 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Overclock**
**$13,500** · E $11,475 · H $14,580 · I $16,200
Total $15,350 · XP to unlock 14,000
*Overclock Ability: Target another tower to supercharge its attack speed for a short time.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon › Projectile**: pierce 3 → pierce 15
- **Attack › Weapon › Projectile › Travel**: speed 375 → speed 750 · lasts 0.24s → lasts 0.12s
- **Attack (CleansingFoam) › Weapon › Projectile › Splits into › Projectile (Splat)**: pierce 10 → pierce 14
- new **Ability (Overclock)**: cooldown 45s
- new **Ability (Overclock) › Overclock**: rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock4 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 0.75, 0.5

> [!abstract]- Full stats at 040
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.7s
>     - **Projectile** pierce 15
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 750 · lasts 0.12s
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
> - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 4
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Splat)** pierce 14
>           - **Lifetime** use Round Time yes · lasts 8.5s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
>       - **Lifetime** lasts 5s
> - **StartOfRoundRateBuff** modifier 0.25 · duration 1
> - **Ability (Overclock)** cooldown 45s
>   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock4 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 0.75, 0.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Ultraboost**
**$72,000** · E $61,200 · H $77,760 · I $86,400
Total $87,350 · XP to unlock 35,000
*Ultra-Overclocked Monkeys gain a small but permanent boost every time they are overclocked.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon › Projectile**: pierce 15 → pierce 30
- **Attack (CleansingFoam) › Weapon › Projectile › Splits into › Projectile (Splat)**: pierce 14 → pierce 24
- new **Ability (Ultraboost)**: cooldown 35s
- new **Ability (Ultraboost) › Overclock**: rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock5 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1
- new **Ability (Ultraboost) › OverclockPermanent**: rate Modifier 0.96 · village Range Modifier 1.015 · max Stacks 10
- removed **Ability (Overclock)**
- removed **Ability (Overclock) › Overclock**

> [!abstract]- Full stats at 050
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.7s
>     - **Projectile** pierce 30
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 750 · lasts 0.12s
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
> - **Attack (CleansingFoam)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 4
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Splat)** pierce 24
>           - **Lifetime** use Round Time yes · lasts 8.5s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Lead yes
>       - **Lifetime** lasts 5s
> - **StartOfRoundRateBuff** modifier 0.25 · duration 1
> - **Ability (Ultraboost)** cooldown 35s
>   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.1 · mutator Save Id Overclock5 · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1
>   - **OverclockPermanent** rate Modifier 0.96 · village Range Modifier 1.015 · max Stacks 10
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Oversize Nails**
**$450** · E $385 · H $485 · I $540
Total $800 · XP to unlock 150
*Massivization allows nails to pop 8 Bloons at once, including frozen. Also increases Foam and Sentry effectiveness.*
%% col-break:68 %%
**Changes** (001)
- **Attack › Weapon › Projectile**: pierce 3 → pierce 8
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Lead
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Pin**
**$220** · E $190 · H $235 · I $265
Total $1,020 · XP to unlock 500
*Pins Bloons in place for a short time when struck.*
%% col-break:68 %%
**Changes** (002)
- new **Attack › Weapon › Projectile › SlowOnPop**: layers 1 · match Layers With Damage yes · lasts 1s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Double Gun**
**$450** · E $385 · H $485 · I $540
Total $1,470 · XP to unlock 1,800
*Two guns for twice the fun.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon**: cooldown 0.7s → cooldown 0.35s
- new **Attack › Weapon › Emission**: projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
- new **Attack › Weapon › Emission › ThrowMarkerOffset (Left)**: rotation 238.1
- new **Attack › Weapon › Emission › ThrowMarkerOffset (Right)**: rotation 238.1
- new **Attack › Weapon › ThrowMarkerOffset (Left)**: rotation 238.1
- new **Attack › Weapon › ThrowMarkerOffset (Right)**: rotation 238.1

> [!abstract]- Full stats at 003
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.35s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **ThrowMarkerOffset (Left)** rotation 238.1
>       - **ThrowMarkerOffset (Right)** rotation 238.1
>     - **Projectile** pierce 8
>       - **Damage** damage 1 · can't damage Lead
>       - **Travel** speed 375 · lasts 0.24s
>       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
>     - **ThrowMarkerOffset (Left)** rotation 238.1
>     - **ThrowMarkerOffset (Right)** rotation 238.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bloon Trap**
**$3,600** · E $3,060 · H $3,890 · I $4,320
Total $5,070 · XP to unlock 11,000
*Bloon trap captures Bloons until full. Select to empty full trap for cash.*
%% col-break:68 %%
**Changes** (004)
- new **Attack (BloonTrap)**: camo ✓ · attack Through Walls yes
- new **Attack (BloonTrap) › Weapon**: cooldown 12s
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable)**: pierce ∞
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › FilterOutTag**: tag Moabs · disable When Support Mutator IDs false
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › Filter › FilterOutTag**: tag Moabs · disable When Support Mutator IDs false
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › Lifetime**: rounds ∞ · use Round Time yes · lasts ∞s
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon**: rbe Capacity 500 · rbe Cash Multiplier 2 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full)**: pierce 500
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Pickup**: collect Radius 100
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Cash**: min $1000 · max $1000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Lifetime**: rounds ∞ · lasts 5s
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › ArriveAtTarget**: time To Take 0.9
- new **Attack (BloonTrap) › Weapon › Projectile (Collidable) › RemoveBloonModifiers**: cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
- new **Attack (BloonTrap) › Weapon › LimitProjectile**: projectile Id Collidable · limit 1 · delay In Frames 167
- new **Attack (BloonTrap) › CloseTargetTrack**: max Offset 4

> [!abstract]- Full stats at 004
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.35s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **ThrowMarkerOffset (Left)** rotation 238.1
>       - **ThrowMarkerOffset (Right)** rotation 238.1
>     - **Projectile** pierce 8
>       - **Damage** damage 1 · can't damage Lead
>       - **Travel** speed 375 · lasts 0.24s
>       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
>     - **ThrowMarkerOffset (Left)** rotation 238.1
>     - **ThrowMarkerOffset (Right)** rotation 238.1
> - **Attack (BloonTrap)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 12s
>     - **Projectile (Collidable)** pierce ∞
>       - **FilterOutTag** tag Moabs · disable When Support Mutator IDs false
>         - **FilterOutTag** tag Moabs · disable When Support Mutator IDs false
>       - **Lifetime** rounds ∞ · use Round Time yes · lasts ∞s
>       - **EatBloon** rbe Capacity 500 · rbe Cash Multiplier 2 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
>         - **Projectile (Full)** pierce 500
>           - **Pickup** collect Radius 100
>           - **Cash** min $1000 · max $1000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
>           - **Lifetime** rounds ∞ · lasts 5s
>       - **ArriveAtTarget** time To Take 0.9
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
>     - **LimitProjectile** projectile Id Collidable · limit 1 · delay In Frames 167
>   - **CloseTargetTrack** max Offset 4
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · XXXL Trap**
**$45,000** · E $38,250 · H $48,600 · I $54,000
Total $50,070 · XP to unlock 40,000
*Huge Bloon traps can trap some of the largest Bloons in them...*
%% col-break:68 %%
**Changes** (005)
- new **CollectCreatedProjectile**: projectile Id Collidable
- new **CollectCreatedProjectile #2**: projectile Id Full
- **Attack (BloonTrap) › Weapon**: cooldown 12s → cooldown 4.6s
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL)**: pierce ∞
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › FilterOutTag (CollidableXXXL)**: tag Bad · disable When Support Mutator IDs false
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › FilterOutTag (CollidableXXXL) #2**: tag Miniboss
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › Filter › FilterOutTag (CollidableXXXL)**: tag Bad · disable When Support Mutator IDs false
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › Filter › FilterOutTag (CollidableXXXL) #2**: tag Miniboss
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › Lifetime**: rounds ∞ · use Round Time yes · lasts ∞s
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › EatBloon**: rbe Capacity 10000 · rbe Cash Multiplier 3 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › EatBloon › Projectile (Full)**: pierce 10000
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › EatBloon › Projectile (Full) › Pickup**: collect Radius 100
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › EatBloon › Projectile (Full) › Cash**: min $20000 · max $20000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › EatBloon › Projectile (Full) › Lifetime**: rounds ∞ · lasts 5s
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › ArriveAtTarget**: time To Take 0.9
- new **Attack (BloonTrap) › Weapon › Projectile (CollidableXXXL) › RemoveBloonModifiers**: cleanse Only If Damaged yes · bloon Tag Exclude List Bad
- **Attack (BloonTrap) › Weapon › LimitProjectile**: projectile Id Collidable → projectile Id CollidableXXXL · delay In Frames 167 → delay In Frames 125 · global For Player yes
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable)**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › FilterOutTag**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › Filter › FilterOutTag**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › Lifetime**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full)**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Pickup**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Cash**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › EatBloon › Projectile (Full) › Lifetime**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › ArriveAtTarget**
- removed **Attack (BloonTrap) › Weapon › Projectile (Collidable) › RemoveBloonModifiers**

> [!abstract]- Full stats at 005
> - **Tower** range 40
> - **CollectCreatedProjectile** projectile Id Collidable
> - **CollectCreatedProjectile #2** projectile Id Full
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.35s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **ThrowMarkerOffset (Left)** rotation 238.1
>       - **ThrowMarkerOffset (Right)** rotation 238.1
>     - **Projectile** pierce 8
>       - **Damage** damage 1 · can't damage Lead
>       - **Travel** speed 375 · lasts 0.24s
>       - **SlowOnPop** layers 1 · match Layers With Damage yes · lasts 1s
>     - **ThrowMarkerOffset (Left)** rotation 238.1
>     - **ThrowMarkerOffset (Right)** rotation 238.1
> - **Attack (BloonTrap)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 4.6s
>     - **Projectile (CollidableXXXL)** pierce ∞
>       - **FilterOutTag (CollidableXXXL)** tag Bad · disable When Support Mutator IDs false
>       - **FilterOutTag (CollidableXXXL) #2** tag Miniboss
>         - **FilterOutTag (CollidableXXXL)** tag Bad · disable When Support Mutator IDs false
>         - **FilterOutTag (CollidableXXXL) #2** tag Miniboss
>       - **Lifetime** rounds ∞ · use Round Time yes · lasts ∞s
>       - **EatBloon** rbe Capacity 10000 · rbe Cash Multiplier 3 · animation State Open 1 · animation State Closed 2 · time Until Close 0.75
>         - **Projectile (Full)** pierce 10000
>           - **Pickup** collect Radius 100
>           - **Cash** min $20000 · max $20000 · salvage 1 · force Create Projectile yes · is Doubleable yes · distribute Bonus Income yes · emitted By Cash Earned Multiplier 1
>           - **Lifetime** rounds ∞ · lasts 5s
>       - **ArriveAtTarget** time To Take 0.9
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes · bloon Tag Exclude List Bad
>     - **LimitProjectile** projectile Id CollidableXXXL · limit 1 · delay In Frames 125 · global For Player yes
>   - **CloseTargetTrack** max Offset 4
%% col-end %%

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
>       - **Damage** damage 300
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Attack (AttackNailgunBackR)** camo ✓
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 15
>       - **Damage** damage 300
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Attack (AttackNailgunBackL)** camo ✓
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 15
>       - **Damage** damage 300
>       - **Travel** speed 375 · lasts 0.1867s
>       - **Slow** match Layers With Damage yes · lasts 5s
>       - **Bonus damage (Boss)** +100 damage vs Boss
> - **Ability (SentryParagonSpawner)** cooldown 20s
>     - **Attack (Spawner)** camo ✓ · range 60 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 1
>           - **Lifetime** lasts 5s
>         - **CreateSequencedTypedTowerCurrentIndex** only Allow One Tower Per Type yes · projectile Displays daf41a57527bcf44a8f5f6d738863dc2, b6f0d0b1d7e374d49b79fe819ab03ec6, f08daa81ee5aa8d4c98327a9260f99ca
>           - **Tower (SentryParagonGreen)** tower SentryParagonGreen
>           - **Tower (SentryParagonRed)** tower SentryParagonRed
>           - **Tower (SentryParagonBlue)** tower SentryParagonBlue
> - **Ability (Paragon Overclock)** cooldown 60s
>   - **Overclock** rate Modifier 0.6 · village Range Modifier 1.15 · mutator Save Id OverclockParagon · max Stacks 1 · tier Based Duration Multiplier 1, 1, 1, 1, 1, 1 · paragon Duration Multiplier 0.25 · is Paragon Mode yes · paragon Zone Range 30 · paragon Zone Lifespan Frames 1800
