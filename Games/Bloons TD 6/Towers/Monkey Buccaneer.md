---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 400
cost_hard: 430
range: 60
damage: 1
pierce: 4
cooldown: 1
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Faster Shooting
  - Double Shot
  - Destroyer
  - Aircraft Carrier
  - Carrier Flagship
path_2:
  - Grape Shot
  - Hot Shot
  - Cannon Ship
  - Monkey Pirates
  - Pirate Lord
path_3:
  - Long Range
  - Crow's Nest
  - Merchantman
  - Favored Trades
  - Trade Empire
paragon: "Navarch of the Seas"
---

# Monkey Buccaneer

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Shoots a single, heavy dart from both sides of the ship. Must be placed in water.*
> **Cost** **$400** · E $340 · H $430 · I $480 ([[Costs and XP|difficulty prices]])
> **Placed on** water · **Range** 60 · **Damage** 1 · **Pierce** 4 · **Cooldown** 1s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 60
- **Attack** camo ✗
  - **Weapon** cooldown 1s
      - **EmissionRotationOffTowerDirection** offset Rotation 90
    - **Projectile** pierce 4
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 200 · lasts 0.6s
    - **FireAlternateWeapon** weapon Id 1
  - **Weapon (Weapon Secondary)** cooldown 0.05s
      - **EmissionRotationOffTowerDirection** offset Rotation -90
    - **Projectile** pierce 4
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 200 · lasts 0.6s
    - **FireWhenAlternateWeaponIsReady** weapon Id 1
    - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Faster Shooting $275 → Double Shot $425 → Destroyer $3,350 → Aircraft Carrier $8,000 → Carrier Flagship $26,000
  total for 500: $38,450
- **Path 2** Grape Shot $550 → Hot Shot $500 → Cannon Ship $900 → Monkey Pirates $3,900 → Pirate Lord $29,000
  total for 050: $35,250
- **Path 3** Long Range $200 → Crow's Nest $350 → Merchantman $2,400 → Favored Trades $5,500 → Trade Empire $23,000
  total for 005: $31,850
- **Paragon** [[#Paragon|Navarch of the Seas]] $550,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Shooting**
**$275** · E $235 · H $295 · I $330
Total $675 · XP to unlock 150
*All weapons on board shoot faster.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon**: cooldown 1s → cooldown 0.75s
- **Attack › Weapon (Weapon Secondary) › FilterTargetAngleFilter**: min Time Between Filter Targets Frames 56 → min Time Between Filter Targets Frames 41
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Double Shot**
**$425** · E $360 · H $460 · I $510
Total $1,100 · XP to unlock 700
*Increases ship weapons fired.*
%% col-break:68 %%
**Changes** (200)
- new **Attack › Weapon › ParallelEmission**: spread Length 3 · count 2 · offset Start -1.5
- new **Attack › Weapon › ParallelEmission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Attack › Weapon (Weapon Secondary) › ParallelEmission**: spread Length 3 · count 2 · offset Start -1.5
- new **Attack › Weapon (Weapon Secondary) › ParallelEmission › EmissionRotationOffTowerDirection**: offset Rotation -90
- removed **Attack › Weapon › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Secondary) › Emission › EmissionRotationOffTowerDirection**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Destroyer**
**$3,350** · E $2,850 · H $3,620 · I $4,020
Total $4,450 · XP to unlock 3,000
*Attacks super duper fast!*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon**: cooldown 0.75s → cooldown 0.15s
- **Attack › Weapon (Weapon Secondary) › FilterTargetAngleFilter**: min Time Between Filter Targets Frames 41 → min Time Between Filter Targets Frames 6

> [!abstract]- Full stats at 300
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.15s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>       - **EmissionRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.6s
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>       - **EmissionRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.6s
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Aircraft Carrier**
**$8,000** · E $6,800 · H $8,640 · I $9,600
Total $12,450 · XP to unlock 12,500
*Launches waves of fighter planes that strafe their targets and fire missiles at MOAB class Bloons.*
%% col-break:68 %%
**Changes** (400)
- **Attack › Weapon › Projectile › Travel**: lasts 0.6s → lasts 0.7s
- **Attack › Weapon (Weapon Secondary) › Projectile › Travel**: lasts 0.6s → lasts 0.7s
- new **Attack (Plane Spawner)**: camo ✓ · attack Through Walls yes
- new **Attack (Plane Spawner) › Weapon**: cooldown 1.25s
- new **Attack (Plane Spawner) › Weapon › Projectile › Travel**: lasts NaNs
- new **Attack (Plane Spawner) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **Attack (Plane Spawner) › Weapon › Projectile › CreateTower › Tower (BuccaneerPlane)**: tower BuccaneerPlane
- new **Attack (Plane Spawner) › Weapon › SubTowerFilter**: base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3
- removed **Attack › Weapon › ParallelEmission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Secondary) › ParallelEmission › EmissionRotationOffTowerDirection**

> [!abstract]- Full stats at 400
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.15s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.7s
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.7s
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6
> - **Attack (Plane Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.25s
>       - **Travel** lasts NaNs
>       - **CreateTower** height 250 · position At Target yes
>         - **Tower (BuccaneerPlane)** tower BuccaneerPlane
>     - **SubTowerFilter** base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Carrier Flagship**
**$26,000** · E $22,100 · H $28,080 · I $31,200
Total $38,450 · XP to unlock 37,000
*Does extra damage. Can place other Monkeys on the upper decks of the ship and increases attack speed of all water based Monkeys and Monkey Aces.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon › Projectile**: pierce 4 → pierce 7
- **Attack › Weapon (Weapon Secondary) › Projectile**: pierce 4 → pierce 7
- new **FlagshipAttackSpeedIncrease**: attack Speed Increase 0.8
- new **AddMakeshiftArea (TowerPlatformfirst)**: points 8.1, -25.37, 37.7, -6.4, -25.37, 37.7, -6.4, -41.07, 37.7, 8, -41.07, 37.7, 8.1, -25.37, 37.7 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
- new **AddMakeshiftArea (TowerPlatformsecond)**: points -9, -14.09, 21.8, -23.1, -14.09, 21.8, -23.1, -30.09, 21.8, -9, -30.09, 21.8, -9, -14.09, 21.8 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes

> [!abstract]- Full stats at 500
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.15s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>     - **Projectile** pierce 7
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.7s
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>     - **Projectile** pierce 7
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.7s
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6
> - **Attack (Plane Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.25s
>       - **Travel** lasts NaNs
>       - **CreateTower** height 250 · position At Target yes
>         - **Tower (BuccaneerPlane)** tower BuccaneerPlane
>     - **SubTowerFilter** base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3
> - **FlagshipAttackSpeedIncrease** attack Speed Increase 0.8
> - **AddMakeshiftArea (TowerPlatformfirst)** points 8.1, -25.37, 37.7, -6.4, -25.37, 37.7, -6.4, -41.07, 37.7, 8, -41.07, 37.7, 8.1, -25.37, 37.7 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
> - **AddMakeshiftArea (TowerPlatformsecond)** points -9, -14.09, 21.8, -23.1, -14.09, 21.8, -23.1, -30.09, 21.8, -9, -30.09, 21.8, -9, -14.09, 21.8 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Grape Shot**
**$550** · E $470 · H $595 · I $660
Total $950 · XP to unlock 200
*Adds a spray of 5 sharpened grapes to the ship.*
%% col-break:68 %%
**Changes** (010)
- new **Attack › Weapon (Weapon Grape Shot Primary)**: cooldown 1.35s
- new **Attack › Weapon (Weapon Grape Shot Primary) › Emission**: spread 90° · count 5
- new **Attack › Weapon (Weapon Grape Shot Primary) › Emission › EmissionArcRotationOffTowerDirection**: offset Rotation 90
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile**: pierce 1
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Travel**: speed 200 · lasts 0.5s
- new **Attack › Weapon (Weapon Grape Shot Primary) › FireAlternateWeapon**: weapon Id 2
- new **Attack › Weapon (Weapon Grape Shot Secondary)**: cooldown 0.05s
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Emission**: spread 90° · count 5
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Emission › EmissionArcRotationOffTowerDirection**: offset Rotation -90
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile**: pierce 1
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Travel**: speed 200 · lasts 0.5s
- new **Attack › Weapon (Weapon Grape Shot Secondary) › FireWhenAlternateWeaponIsReady**: weapon Id 2
- new **Attack › Weapon (Weapon Grape Shot Secondary) › FilterTargetAngleFilter**: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Hot Shot**
**$500** · E $425 · H $540 · I $600
Total $1,450 · XP to unlock 650
*Burning hot grape shot can pop Lead Bloons and set Bloons on fire.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Damage**: can't damage Lead, Frozen → can't damage Purple
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Applies to bloon**: layers ∞ · lasts 3.1s
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Applies to bloon › Damage over time**: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Damage**: can't damage Lead, Frozen → can't damage Purple
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Applies to bloon**: layers ∞ · lasts 3.1s
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Applies to bloon › Damage over time**: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Cannon Ship**
**$900** · E $765 · H $970 · I $1,080
Total $2,350 · XP to unlock 2,700
*Adds a powerful cannon that shoots out powerful bombs.*
%% col-break:68 %%
**Changes** (030)
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Damage**: damage 1 → damage 3
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Damage**: damage 1 → damage 3
- new **Attack › Weapon (Weapon Cannon Primary)**: cooldown 1.3s
- new **Attack › Weapon (Weapon Cannon Primary) › Emission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › Travel**: speed 200 · lasts 0.6s
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion)**: pierce 20
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag)**: pass On Collided With yes
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag)**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**: speed 300 · lasts 0.1667s
- new **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Emission**: spread 360° · count 8
- new **Attack › Weapon (Weapon Cannon Primary) › FireAlternateWeapon**: weapon Id 3
- new **Attack › Weapon (Weapon Cannon Secondary)**: cooldown 0.05s
- new **Attack › Weapon (Weapon Cannon Secondary) › Emission › EmissionRotationOffTowerDirection**: offset Rotation -90
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › Travel**: speed 200 · lasts 0.6s
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion)**: pierce 20
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag)**: pass On Collided With yes
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag)**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**: speed 300 · lasts 0.1667s
- new **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Emission**: spread 360° · count 8
- new **Attack › Weapon (Weapon Cannon Secondary) › FilterTargetAngleFilter**: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 75
- new **Attack › Weapon (Weapon Cannon Secondary) › FireWhenAlternateWeaponIsReady**: weapon Id 3
- removed **Attack › Weapon**
- removed **Attack › Weapon › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › Damage**
- removed **Attack › Weapon › Projectile › Travel**
- removed **Attack › Weapon › FireAlternateWeapon**

> [!abstract]- Full stats at 030
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>       - **EmissionRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 4
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 200 · lasts 0.6s
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
>   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 1
>       - **Damage** damage 3 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
>     - **FireAlternateWeapon** weapon Id 2
>   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 1
>       - **Damage** damage 3 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
>     - **FireWhenAlternateWeaponIsReady** weapon Id 2
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>   - **Weapon (Weapon Cannon Primary)** cooldown 1.3s
>       - **EmissionRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** lasts 0.05s
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>         - **Emission** spread 360° · count 8
>     - **FireAlternateWeapon** weapon Id 3
>   - **Weapon (Weapon Cannon Secondary)** cooldown 0.05s
>       - **EmissionRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** lasts 0.05s
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>         - **Emission** spread 360° · count 8
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 75
>     - **FireWhenAlternateWeaponIsReady** weapon Id 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Monkey Pirates**
**$3,900** · E $3,315 · H $4,210 · I $4,680
Total $6,250 · XP to unlock 13,000
*Adds 2 cannons to the ship and attacks do more damage. MOAB Takedown Ability: harpoons a MOAB class Bloon and brings it down.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Damage**: damage 3 → damage 4
- new **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Damage**: damage 3 → damage 4
- new **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- new **Attack › Weapon (Weapon Cannon Arc Primary)**: cooldown 1.3s
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Emission**: spread 75° · count 3
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Emission › EmissionArcRotationOffTowerDirection**: offset Rotation 90
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › Travel**: speed 200 · lasts 0.6s
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit › Projectile (Explosion)**: pierce 20
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag)**: pass On Collided With yes
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Projectile (Frag)**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**: speed 300 · lasts 0.1667s
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Emission**: spread 360° · count 8
- new **Attack › Weapon (Weapon Cannon Arc Primary) › FireAlternateWeapon**: weapon Id 4
- new **Attack › Weapon (Weapon Cannon Arc Secondary)**: cooldown 0.05s
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Emission**: spread 75° · count 3
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Emission › EmissionArcRotationOffTowerDirection**: offset Rotation -90
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › Travel**: speed 200 · lasts 0.6s
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit › Projectile (Explosion)**: pierce 20
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag)**: pass On Collided With yes
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Projectile (Frag)**: max pierce 1 · pierce 1
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**: speed 300 · lasts 0.1667s
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Emission**: spread 360° · count 8
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › FireWhenAlternateWeaponIsReady**: weapon Id 4
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › FilterTargetAngleFilter**: field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
- new **Ability (MOAB Takedown)**: cooldown 45s
- new **Ability (MOAB Takedown) › Activates attack**: lasts -1s
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple)**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon**: cooldown 99999s
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › GrappleEmission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile**: pierce ∞
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › MoabTakedown**: speed 150 · multiplier 2 · destroy Bloon Radius 6
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › TravelTowardsEmitTower**: lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › LinearTravel**: force Collision On Snap yes · speed 2000 · lasts ∞s
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable**: hooks 1 · zomg Hooks Required ∞ · bad Hooks Required ∞
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable › GrappleEmission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Filter › FilterWithTags**: inclusive yes
- removed **Attack › Weapon (Weapon Secondary)**
- removed **Attack › Weapon (Weapon Secondary) › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Secondary) › Projectile**
- removed **Attack › Weapon (Weapon Secondary) › Projectile › Damage**
- removed **Attack › Weapon (Weapon Secondary) › Projectile › Travel**
- removed **Attack › Weapon (Weapon Secondary) › FireWhenAlternateWeaponIsReady**
- removed **Attack › Weapon (Weapon Secondary) › FilterTargetAngleFilter**
- removed **Attack › Weapon (Weapon Cannon Primary)**
- removed **Attack › Weapon (Weapon Cannon Primary) › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › Travel**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion)**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag)**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag)**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**
- removed **Attack › Weapon (Weapon Cannon Primary) › Projectile › On hit (frag) › Emission**
- removed **Attack › Weapon (Weapon Cannon Primary) › FireAlternateWeapon**
- removed **Attack › Weapon (Weapon Cannon Secondary)**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › Travel**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion)**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag)**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag)**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Travel**
- removed **Attack › Weapon (Weapon Cannon Secondary) › Projectile › On hit (frag) › Emission**
- removed **Attack › Weapon (Weapon Cannon Secondary) › FilterTargetAngleFilter**
- removed **Attack › Weapon (Weapon Cannon Secondary) › FireWhenAlternateWeaponIsReady**

> [!abstract]- Full stats at 040
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 1
>       - **Damage** damage 4 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
>       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>     - **FireAlternateWeapon** weapon Id 2
>   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 1
>       - **Damage** damage 4 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
>       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>     - **FireWhenAlternateWeaponIsReady** weapon Id 2
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>   - **Weapon (Weapon Cannon Arc Primary)** cooldown 1.3s
>     - **Emission** spread 75° · count 3
>       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +5 damage vs Moabs
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>         - **Emission** spread 360° · count 8
>     - **FireAlternateWeapon** weapon Id 4
>   - **Weapon (Weapon Cannon Arc Secondary)** cooldown 0.05s
>     - **Emission** spread 75° · count 3
>       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +5 damage vs Moabs
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>         - **Emission** spread 360° · count 8
>     - **FireWhenAlternateWeaponIsReady** weapon Id 4
>     - **FilterTargetAngleFilter** field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
> - **Ability (MOAB Takedown)** cooldown 45s
>   - **Activates attack** lasts -1s
>     - **Attack (Grapple)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>           - **EmissionRotationOffTowerDirection** offset Rotation 90
>         - **Projectile** pierce ∞
>           - **MoabTakedown** speed 150 · multiplier 2 · destroy Bloon Radius 6
>           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>       - **TargetGrapplable** hooks 1 · zomg Hooks Required ∞ · bad Hooks Required ∞
>           - **EmissionRotationOffTowerDirection** offset Rotation 90
>         - **FilterWithTags** inclusive yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Pirate Lord**
**$29,000** · E $24,650 · H $31,320 · I $34,800
Total $35,250 · XP to unlock 35,000
*Greatly improved power and can shoot many grappling hooks at once, plundering extra cash from each MOAB-class Bloon taken down.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon (Weapon Grape Shot Primary)**: cooldown 1.35s → cooldown 0.8775s
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Damage**: damage 4 → damage 8
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Applies to bloon › Damage over time**: damage 2 → damage 9
- **Attack › Weapon (Weapon Grape Shot Primary) › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +4 damage vs Ceramic
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Damage**: damage 4 → damage 8
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Applies to bloon › Damage over time**: damage 2 → damage 9
- **Attack › Weapon (Weapon Grape Shot Secondary) › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +4 damage vs Ceramic
- **Attack › Weapon (Weapon Grape Shot Secondary) › FilterTargetAngleFilter**: min Time Between Filter Targets Frames 77 → min Time Between Filter Targets Frames 49
- **Attack › Weapon (Weapon Cannon Arc Primary)**: cooldown 1.3s → cooldown 0.845s
- **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs → +8 damage vs Moabs
- **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 → damage 6
- new **Attack › Weapon (Weapon Cannon Arc Primary) › Projectile › On hit (frag) › Projectile (Frag) › Bonus damage (Moabs)**: +3 damage vs Moabs
- **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs → +8 damage vs Moabs
- **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 → damage 6
- new **Attack › Weapon (Weapon Cannon Arc Secondary) › Projectile › On hit (frag) › Projectile (Frag) › Bonus damage (Moabs)**: +3 damage vs Moabs
- new **Ability (ZOMG Takedown)**: cooldown 30s
- new **Ability (ZOMG Takedown) › Activates attack**: lasts -1s
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple)**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon**: cooldown 99999s
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon › GrappleEmission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile**: pierce ∞
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › MoabTakedown**: speed 150 · increase Moab Bloon Worth yes · multiplier 2 · destroy Bloon Radius 6
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › TravelTowardsEmitTower**: lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › LinearTravel**: force Collision On Snap yes · speed 2000 · lasts ∞s
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable**: hooks 6 · zomg Hooks Required 3 · bad Hooks Required ∞
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable › GrappleEmission › EmissionRotationOffTowerDirection**: offset Rotation 90
- new **Ability (ZOMG Takedown) › Activates attack › Attack (Grapple) › Filter › FilterWithTags**: inclusive yes
- removed **Ability (MOAB Takedown)**
- removed **Ability (MOAB Takedown) › Activates attack**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple)**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › GrappleEmission › EmissionRotationOffTowerDirection**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › MoabTakedown**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › TravelTowardsEmitTower**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Weapon › Projectile › LinearTravel**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › TargetGrapplable › GrappleEmission › EmissionRotationOffTowerDirection**
- removed **Ability (MOAB Takedown) › Activates attack › Attack (Grapple) › Filter › FilterWithTags**

> [!abstract]- Full stats at 050
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon (Weapon Grape Shot Primary)** cooldown 0.8775s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 1
>       - **Damage** damage 8 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
>       - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>     - **FireAlternateWeapon** weapon Id 2
>   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
>     - **Emission** spread 90° · count 5
>       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 1
>       - **Damage** damage 8 · can't damage Purple
>       - **Travel** speed 200 · lasts 0.5s
>       - **Applies to bloon** layers ∞ · lasts 3.1s
>         - **Damage over time** damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
>       - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>     - **FireWhenAlternateWeaponIsReady** weapon Id 2
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 49
>   - **Weapon (Weapon Cannon Arc Primary)** cooldown 0.845s
>     - **Emission** spread 75° · count 3
>       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +8 damage vs Moabs
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 6 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>           - **Bonus damage (Moabs)** +3 damage vs Moabs
>         - **Emission** spread 360° · count 8
>     - **FireAlternateWeapon** weapon Id 4
>   - **Weapon (Weapon Cannon Arc Secondary)** cooldown 0.05s
>     - **Emission** spread 75° · count 3
>       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +8 damage vs Moabs
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Frag)** max pierce 1 · pierce 1
>           - **Damage** damage 6 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1667s
>           - **Bonus damage (Moabs)** +3 damage vs Moabs
>         - **Emission** spread 360° · count 8
>     - **FireWhenAlternateWeaponIsReady** weapon Id 4
>     - **FilterTargetAngleFilter** field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
> - **Ability (ZOMG Takedown)** cooldown 30s
>   - **Activates attack** lasts -1s
>     - **Attack (Grapple)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>           - **EmissionRotationOffTowerDirection** offset Rotation 90
>         - **Projectile** pierce ∞
>           - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 2 · destroy Bloon Radius 6
>           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>       - **TargetGrapplable** hooks 6 · zomg Hooks Required 3 · bad Hooks Required ∞
>           - **EmissionRotationOffTowerDirection** offset Rotation 90
>         - **FilterWithTags** inclusive yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Long Range**
**$200** · E $170 · H $215 · I $240
Total $600 · XP to unlock 150
*Much longer range, and projectiles fly faster and pierce more.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 60 → range 71
- **Attack › Weapon › Projectile**: pierce 4 → pierce 6
- **Attack › Weapon › Projectile › Travel**: speed 200 → speed 250
- **Attack › Weapon (Weapon Secondary) › Projectile**: pierce 4 → pierce 6
- **Attack › Weapon (Weapon Secondary) › Projectile › Travel**: speed 200 → speed 250
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Crow's Nest**
**$350** · E $300 · H $380 · I $420
Total $950 · XP to unlock 600
*Allows the ship to hit Camo Bloons.*
%% col-break:68 %%
**Changes** (002)
- **Attack**: camo ✗ → camo ✓
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Merchantman**
**$2,400** · E $2,040 · H $2,590 · I $2,880
Total $3,350 · XP to unlock 3,100
*Generates cash each round automatically, and deals more damage when over 10,000 saved cash.*
%% col-break:68 %%
**Changes** (003)
- new **Attack › Weapon › Projectile › DamageModifierForCashAmount**: damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
- new **Attack › Weapon (Weapon Secondary) › Projectile › DamageModifierForCashAmount**: damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
- new **PerRoundCashBonusTower**: cash Per Round 200 · lasts 1s

> [!abstract]- Full stats at 003
> - **Tower** range 71
> - **Attack** camo ✓
>   - **Weapon** cooldown 1s
>       - **EmissionRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 6
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **DamageModifierForCashAmount** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>       - **EmissionRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 6
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **DamageModifierForCashAmount** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
> - **PerRoundCashBonusTower** cash Per Round 200 · lasts 1s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Favored Trades**
**$5,500** · E $4,675 · H $5,940 · I $6,600
Total $8,850 · XP to unlock 10,000
*Attacks faster and deals more damage when over 50,000 saved cash. Generates lots of money per round. Monkeys in radius have increased sell value.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon**: cooldown 1s → cooldown 0.5s
- new **Attack › Weapon › Projectile › DamageModifierForCashAmount (Projectile)**: damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
- new **Attack › Weapon › Projectile › DamageModifierForCashAmount (Projectile) #2**: damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
- new **Attack › Weapon (Weapon Secondary) › Projectile › DamageModifierForCashAmount (Projectile)**: damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
- new **Attack › Weapon (Weapon Secondary) › Projectile › DamageModifierForCashAmount (Projectile) #2**: damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
- **Attack › Weapon (Weapon Secondary) › FilterTargetAngleFilter**: min Time Between Filter Targets Frames 56 → min Time Between Filter Targets Frames 26
- **PerRoundCashBonusTower**: cash Per Round 200 → cash Per Round 500
- new **CashbackZone**: max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3
- removed **Attack › Weapon › Projectile › DamageModifierForCashAmount**
- removed **Attack › Weapon (Weapon Secondary) › Projectile › DamageModifierForCashAmount**

> [!abstract]- Full stats at 004
> - **Tower** range 71
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.5s
>       - **EmissionRotationOffTowerDirection** offset Rotation 90
>     - **Projectile** pierce 6
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>       - **EmissionRotationOffTowerDirection** offset Rotation -90
>     - **Projectile** pierce 6
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 26
> - **PerRoundCashBonusTower** cash Per Round 500 · lasts 1s
> - **CashbackZone** max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Trade Empire**
**$23,000** · E $19,550 · H $24,840 · I $27,600
Total $31,850 · XP to unlock 40,000
*Generates more cash per round. Grants up to 20 Merchantmen bonus damage and an income bonus that increases with every Merchantman owned up to 20 times.*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +1 damage vs Moabs
- **Attack › Weapon (Weapon Secondary) › Projectile › Damage**: damage 1 → damage 2
- new **Attack › Weapon (Weapon Secondary) › Projectile › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **Attack › Weapon (Weapon Secondary) › Projectile › Bonus damage (Moabs)**: +1 damage vs Moabs
- **PerRoundCashBonusTower**: cash Per Round 500 → cash Per Round 800
- new **TradeEmpireBuff**: max Stack Size 20 · cash Per Round Per Mechantship 10 · cash Per Round Per Favoured Trades 20 · max Merchantman Cap Bonus 20 · damage Buff 1 · ceramic Damage Buff 1 · moab Damage Buff 1
- removed **Attack › Weapon › Emission › EmissionRotationOffTowerDirection**
- removed **Attack › Weapon (Weapon Secondary) › Emission › EmissionRotationOffTowerDirection**

> [!abstract]- Full stats at 005
> - **Tower** range 71
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.5s
>     - **Projectile** pierce 6
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
>       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
>     - **FireAlternateWeapon** weapon Id 1
>   - **Weapon (Weapon Secondary)** cooldown 0.05s
>     - **Projectile** pierce 6
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Travel** speed 250 · lasts 0.6s
>       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
>       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10000 · stack Id merchant_cash_scale
>       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50000 · stack Id merchant_cash_scale
>     - **FireWhenAlternateWeaponIsReady** weapon Id 1
>     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 26
> - **PerRoundCashBonusTower** cash Per Round 800 · lasts 1s
> - **TradeEmpireBuff** max Stack Size 20 · cash Per Round Per Mechantship 10 · cash Per Round Per Favoured Trades 20 · max Merchantman Cap Bonus 20 · damage Buff 1 · ceramic Damage Buff 1 · moab Damage Buff 1
> - **CashbackZone** max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3
%% col-end %%

## Paragon

**Navarch of the Seas** · **$550,000** · E $467,500 · H $594,000 · I $660,000
*The greatest thing ever to float on water.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 60
> - **MultiHookManager** min Time Between Hooks 1 · reload Time 10
> - **Attack (TurretRight1)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 135 · angle Degrees 180 · use Tower Origin yes
> - **Attack (TurretRight2)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 90 · angle Degrees 180 · use Tower Origin yes
> - **Attack (TurretRight3)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 45 · angle Degrees 180 · use Tower Origin yes
> - **Attack (TurretLeft1)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 225 · angle Degrees 180 · use Tower Origin yes
> - **Attack (TurretLeft2)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 270 · angle Degrees 180 · use Tower Origin yes
> - **Attack (TurretLeft3)** camo ✓
>   - **Weapon (WeaponCannonballs)** cooldown 0.25s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 200 · lasts 0.7s
>         - **Projectile (Explosion)** pierce 28
>           - **Damage** damage 60
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25
>       - **Travel** speed 200 · lasts 0.6s
>       - **Bonus damage (Moabs)** +30 damage vs Moabs
>       - **Bonus damage (Boss)** +30 damage vs Boss
>     - **FilterBloonsToWithinAngle** origin Degrees 315 · angle Degrees 180 · use Tower Origin yes
> - **Attack (Plane Spawner)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.25s
>       - **Travel** lasts NaNs
>       - **CreateTower** height 250 · position At Target yes
>         - **Tower (BuccaneerParagonPlane)** tower BuccaneerParagonPlane
>     - **SubTowerFilter** base Sub Tower Id BuccaneerParagonPlane · base Sub Tower Ids BuccaneerParagonPlane · max Number Of Sub Towers 3
> - **FlagshipAttackSpeedIncrease** attack Speed Increase 0.85
> - **FlagshipAttackSpeedIncrease (Paragon)** attack Speed Increase 0.85 · only Affect Paragon yes · dont Affect Self yes
> - **AddMakeshiftArea (TowerPlatformfirst)** points 22.9, -15.6, 16, 8.8, -15.6, 16, 8.8, -31.6, 16, 22.9, -31.6, 16, 22.9, -15.6, 16 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
> - **AddMakeshiftArea (TowerPlatformsecond)** points -9, -15.6, 16, -23.1, -15.6, 16, -23.1, -31.6, 16, -9, -31.6, 16, -9, -15.6, 16 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
> - **Attack (Grapple1)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple2)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple3)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple4)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple5)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple6)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple7)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple8)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple9)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **Attack (Grapple10)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile** pierce ∞
>       - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 1 · destroy Bloon Radius 6
>       - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>       - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>   - **TargetGrapplable** hooks 1 · zomg Hooks Required 2 · bad Hooks Required ∞
>     - **FilterOutTag** tag Boss
> - **PerRoundCashBonusTower** cash Per Round 3200 · lasts 1s
> - **TradeEmpireBuff** max Stack Size 40 · cash Per Round Per Mechantship 10 · cash Per Round Per Favoured Trades 20 · max Merchantman Cap Bonus 40 · damage Buff 10 · ceramic Damage Buff 10 · moab Damage Buff 10
> - **CashbackZone** max Stack Size 1 · cashback Zone Multiplier 0.12 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 1
> - **Ability (Large BAD Harpoon)** cooldown 30s
>   - **Activates attack** lasts -1s
>     - **Attack (Grapple)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce ∞
>           - **MoabTakedown** speed 150 · multiplier 2 · destroy Bloon Radius 6
>           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>       - **TargetGrapplable** hooks 1 · zomg Hooks Required 1 · bad Hooks Required 1
>         - **FilterOutTag** tag Boss
