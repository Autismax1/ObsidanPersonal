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

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *Shoots a single, heavy dart from both sides of the ship. Must be placed in water.*
> **Cost** **$400** · E $340 · H $430 · I $480 ([[Costs and XP|difficulty prices]])
> **Placed on** water · **Range** 60 · **Damage** 1 · **Pierce** 4 · **Cooldown** 1s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Monkey Buccaneer.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 0-2-0 Hot Shot · 4-0-0 Aircraft Carrier | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✓ | — | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✓ | — | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | 0-0-2 Crow's Nest · 4-0-0 Aircraft Carrier | [[Damage and Immunities#Help with Camo\|16 effects]] |

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $400 | $400 | 1 | 4 | 1 | 60 | ✗ | Lead, Frozen |
| **1-0-0** | Faster Shooting | $275 | $675 | 1 | 4 | 0.75 | 60 | ✗ | Lead, Frozen |
| **2-0-0** | Double Shot | $425 | $1,100 | 1 | 4 | 0.75 | 60 | ✗ | Lead, Frozen |
| **3-0-0** | Destroyer | $3,350 | $4,450 | 1 | 4 | 0.15 | 60 | ✗ | Lead, Frozen |
| **4-0-0** | Aircraft Carrier | $8,000 | $12,450 | 1 | 4 | 0.15 | 60 | ✗ | Lead, Frozen |
| **5-0-0** | Carrier Flagship | $26,000 | $38,450 | 1 | 7 | 0.15 | 60 | ✗ | Lead, Frozen |
| **0-1-0** | Grape Shot | $550 | $950 | 1 | 4 | 1 | 60 | ✗ | Lead, Frozen |
| **0-2-0** | Hot Shot | $500 | $1,450 | 1 | 4 | 1 | 60 | ✗ | Lead, Frozen |
| **0-3-0** | Cannon Ship | $900 | $2,350 | 1 | 4 | 0.05 | 60 | ✗ | Lead, Frozen |
| **0-4-0** | Monkey Pirates | $3,900 | $6,250 | 4 | 1 | 1.35 | 60 | ✗ | Purple |
| **0-5-0** | Pirate Lord | $29,000 | $35,250 | 8 | 1 | 0.8775 | 60 | ✗ | Purple |
| **0-0-1** | Long Range | $200 | $600 | 1 | 6 | 1 | 71 | ✗ | Lead, Frozen |
| **0-0-2** | Crow's Nest | $350 | $950 | 1 | 6 | 1 | 71 | ✓ | Lead, Frozen |
| **0-0-3** | Merchantman | $2,400 | $3,350 | 1 | 6 | 1 | 71 | ✓ | Lead, Frozen |
| **0-0-4** | Favored Trades | $5,500 | $8,850 | 1 | 6 | 0.5 | 71 | ✓ | Lead, Frozen |
| **0-0-5** | Trade Empire | $23,000 | $31,850 | 2 | 6 | 0.5 | 71 | ✓ | Lead, Frozen |
| Paragon | Navarch of the Seas | $550,000 |  | 60 | 28 | 0.25 | 60 | ✓ | — |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Faster Shooting · $275
> ![[BTD6 Monkey Buccaneer 1-0-0.png|100]]
> *All weapons on board shoot faster.*
> E $235 · H $295 · I $330 · XP 150 · total $675
>
> **Changes**
> - cooldown -25% (1→0.75s)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.75s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41

> [!info]- 2 · Double Shot · $425
> ![[BTD6 Monkey Buccaneer 2-0-0.png|100]]
> *Increases ship weapons fired.*
> E $360 · H $460 · I $510 · XP 700 · total $1,100
>
> **Changes**
> - new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new EmissionRotationOffTowerDirection: offset Rotation -90
> - loses EmissionRotationOffTowerDirection
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.75s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41

> [!info]- 3 · Destroyer · $3,350
> ![[BTD6 Monkey Buccaneer 3-0-0.png|100]]
> *Attacks super duper fast!*
> E $2,850 · H $3,620 · I $4,020 · XP 3,000 · total $4,450
>
> **Changes**
> - cooldown -80% (0.75→0.15s)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −35 (41→6)
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.15s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6

> [!info]- 4 · Aircraft Carrier · $8,000
> ![[BTD6 Monkey Buccaneer 4-0-0.png|100]]
> *Launches waves of fighter planes that strafe their targets and fire missiles at MOAB class Bloons.*
> E $6,800 · H $8,640 · I $9,600 · XP 12,500 · total $12,450
>
> **Changes**
> - lifespan +0.1 (0.6→0.7)
> - new Attack (Plane Spawner): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 1.25s
> - new Travel: lasts NaNs
> - new CreateTower: height 250 · position At Target yes
> - new Tower (BuccaneerPlane): tower BuccaneerPlane
> - new SubTowerFilter: base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3
> - loses EmissionRotationOffTowerDirection
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.15s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.7s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.7s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6
> > - **Attack (Plane Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 1.25s
> >       - **Travel** lasts NaNs
> >       - **CreateTower** height 250 · position At Target yes
> >         - **Tower (BuccaneerPlane)** tower BuccaneerPlane
> >     - **SubTowerFilter** base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3

> [!info]- 5 · Carrier Flagship · $26,000
> ![[BTD6 Monkey Buccaneer 5-0-0.png|100]]
> *Does extra damage. Can place other Monkeys on the upper decks of the ship and increases attack speed of all water based Monkeys and Monkey Aces.*
> E $22,100 · H $28,080 · I $31,200 · XP 37,000 · total $38,450
>
> **Changes**
> - pierce +3 (4→7)
> - lifespan −NaN (NaN→NaN)
> - new FlagshipAttackSpeedIncrease: attack Speed Increase 0.8
> - new AddMakeshiftArea (TowerPlatformfirst): points 8.1, -25.37, 37.7, -6.4, -25.37, 37.7, -6.4, -41.07, 37.7, 8, -41.07, 37.7, 8.1, -25.37, 37.7 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
> - new AddMakeshiftArea (TowerPlatformsecond): points -9, -14.09, 21.8, -23.1, -14.09, 21.8, -23.1, -30.09, 21.8, -9, -30.09, 21.8, -9, -14.09, 21.8 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.15s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >     - **Projectile** pierce 7
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.7s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
> >     - **Projectile** pierce 7
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.7s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 6
> > - **Attack (Plane Spawner)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 1.25s
> >       - **Travel** lasts NaNs
> >       - **CreateTower** height 250 · position At Target yes
> >         - **Tower (BuccaneerPlane)** tower BuccaneerPlane
> >     - **SubTowerFilter** base Sub Tower Id BuccaneerPlane · base Sub Tower Ids BuccaneerPlane · max Number Of Sub Towers 3
> > - **FlagshipAttackSpeedIncrease** attack Speed Increase 0.8
> > - **AddMakeshiftArea (TowerPlatformfirst)** points 8.1, -25.37, 37.7, -6.4, -25.37, 37.7, -6.4, -41.07, 37.7, 8, -41.07, 37.7, 8.1, -25.37, 37.7 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes
> > - **AddMakeshiftArea (TowerPlatformsecond)** points -9, -14.09, 21.8, -23.1, -14.09, 21.8, -23.1, -30.09, 21.8, -9, -30.09, 21.8, -9, -14.09, 21.8 · new Area Type 2 · filter In Tower Sizes small, medium · filter Out Specific Towers BananaFarm, Ace, HeliPilot · ignore ZAxis Tower Collision yes · destroy Towers On Area When Sold yes · dont Destroy Towers When Area Changes yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Grape Shot · $550
> ![[BTD6 Monkey Buccaneer 0-1-0.png|100]]
> *Adds a spray of 5 sharpened grapes to the ship.*
> E $470 · H $595 · I $660 · XP 200 · total $950
>
> **Changes**
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
> >   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.5s
> >     - **FireAlternateWeapon** weapon Id 2
> >   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.5s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 2
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77

> [!info]- 2 · Hot Shot · $500
> ![[BTD6 Monkey Buccaneer 0-2-0.png|100]]
> *Burning hot grape shot can pop Lead Bloons and set Bloons on fire.*
> E $425 · H $540 · I $600 · XP 650 · total $1,450
>
> **Changes**
> - can't damage Purple
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
> >   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 1 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >     - **FireAlternateWeapon** weapon Id 2
> >   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 1 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 2
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77

> [!info]- 3 · Cannon Ship · $900
> ![[BTD6 Monkey Buccaneer 0-3-0.png|100]]
> *Adds a powerful cannon that shoots out powerful bombs.*
> E $765 · H $970 · I $1,080 · XP 2,700 · total $2,350
>
> **Changes**
> - damage +2 (1→3)
> - new Weapon (Weapon Cannon Primary): cooldown 1.3s
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new Projectile: max pierce 1 · pierce 1
> - new Travel: speed 200 · lasts 0.6s
> - new Projectile (Explosion): pierce 20
> - new Damage: damage 2 · can't damage Black
> - new Lifetime: lasts 0.05s
> - new On hit (frag): pass On Collided With yes
> - new Projectile (Frag): max pierce 1 · pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 300 · lasts 0.1667s
> - new Emission: spread 360° · count 8
> - new FireAlternateWeapon: weapon Id 3
> - new Weapon (Weapon Cannon Secondary): cooldown 0.05s
> - new EmissionRotationOffTowerDirection: offset Rotation -90
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 75
> - new FireWhenAlternateWeaponIsReady: weapon Id 3
> - loses Weapon
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireAlternateWeapon
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 4
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 200 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
> >   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 3 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >     - **FireAlternateWeapon** weapon Id 2
> >   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 3 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 2
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
> >   - **Weapon (Weapon Cannon Primary)** cooldown 1.3s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 2 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 1 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >         - **Emission** spread 360° · count 8
> >     - **FireAlternateWeapon** weapon Id 3
> >   - **Weapon (Weapon Cannon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 2 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 1 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >         - **Emission** spread 360° · count 8
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 75
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 3

> [!info]- 4 · Monkey Pirates · $3,900
> ![[BTD6 Monkey Buccaneer 0-4-0.png|100]]
> *Adds 2 cannons to the ship and attacks do more damage. MOAB Takedown Ability: harpoons a MOAB class Bloon and brings it down.*
> E $3,315 · H $4,210 · I $4,680 · XP 13,000 · total $6,250
>
> **Changes**
> - damage +1 (3→4)
> - new Bonus damage (Ceramic): +2 damage vs Ceramic
> - new Weapon (Weapon Cannon Arc Primary): cooldown 1.3s
> - new Emission: spread 75° · count 3
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: max pierce 1 · pierce 1
> - new Travel: speed 200 · lasts 0.6s
> - new Projectile (Explosion): pierce 20
> - new Damage: damage 3 · can't damage Black
> - new Lifetime: lasts 0.05s
> - new Bonus damage (Moabs): +5 damage vs Moabs
> - new On hit (frag): pass On Collided With yes
> - new Projectile (Frag): max pierce 1 · pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 300 · lasts 0.1667s
> - new Emission: spread 360° · count 8
> - new FireAlternateWeapon: weapon Id 4
> - new Weapon (Weapon Cannon Arc Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 4
> - new FilterTargetAngleFilter: field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
> - new Ability (MOAB Takedown): cooldown 45s
> - new Activates attack: lasts -1s
> - new Attack (Grapple): camo ✗ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 99,999s
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce ∞
> - new MoabTakedown: speed 150 · multiplier 2 · destroy Bloon Radius 6
> - new TravelTowardsEmitTower: lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
> - new LinearTravel: force Collision On Snap yes · speed 2000 · lasts ∞s
> - new TargetGrapplable: hooks 1 · zomg Hooks Required ∞ · bad Hooks Required ∞
> - new FilterWithTags: inclusive yes
> - loses Weapon (Weapon Secondary)
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireWhenAlternateWeaponIsReady
> - loses FilterTargetAngleFilter
> - loses Weapon (Weapon Cannon Primary)
> - loses Projectile (Explosion)
> - loses Lifetime
> - loses On hit (frag)
> - loses Projectile (Frag)
> - loses Emission
> - loses FireAlternateWeapon
> - loses Weapon (Weapon Cannon Secondary)
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon (Weapon Grape Shot Primary)** cooldown 1.35s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 4 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
> >     - **FireAlternateWeapon** weapon Id 2
> >   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 4 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> >       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 2
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
> >   - **Weapon (Weapon Cannon Arc Primary)** cooldown 1.3s
> >     - **Emission** spread 75° · count 3
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 3 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >           - **Bonus damage (Moabs)** +5 damage vs Moabs
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 1 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >         - **Emission** spread 360° · count 8
> >     - **FireAlternateWeapon** weapon Id 4
> >   - **Weapon (Weapon Cannon Arc Secondary)** cooldown 0.05s
> >     - **Emission** spread 75° · count 3
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 3 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >           - **Bonus damage (Moabs)** +5 damage vs Moabs
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 1 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >         - **Emission** spread 360° · count 8
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 4
> >     - **FilterTargetAngleFilter** field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
> > - **Ability (MOAB Takedown)** cooldown 45s
> >   - **Activates attack** lasts -1s
> >     - **Attack (Grapple)** camo ✗ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 99,999s
> >           - **EmissionRotationOffTowerDirection** offset Rotation 90
> >         - **Projectile** pierce ∞
> >           - **MoabTakedown** speed 150 · multiplier 2 · destroy Bloon Radius 6
> >           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
> >           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
> >       - **TargetGrapplable** hooks 1 · zomg Hooks Required ∞ · bad Hooks Required ∞
> >           - **EmissionRotationOffTowerDirection** offset Rotation 90
> >         - **FilterWithTags** inclusive yes

> [!info]- 5 · Pirate Lord · $29,000
> ![[BTD6 Monkey Buccaneer 0-5-0.png|100]]
> *Greatly improved power and can shoot many grappling hooks at once, plundering extra cash from each MOAB-class Bloon taken down.*
> E $24,650 · H $31,320 · I $34,800 · XP 35,000 · total $35,250
>
> **Changes**
> - Weapon (Weapon Grape Shot Primary): cooldown -35% (1.35→0.8775s)
> - damage +4 (4→8)
> - Damage over time: damage +7 (2→9)
> - Bonus damage (Ceramic): +4 damage vs Ceramic (was +2)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −28 (77→49)
> - Weapon (Weapon Cannon Arc Primary): cooldown -35% (1.3→0.845s)
> - Bonus damage (Moabs): +8 damage vs Moabs (was +5)
> - damage +5 (1→6)
> - new Bonus damage (Moabs): +3 damage vs Moabs
> - new Ability (ZOMG Takedown): cooldown 30s
> - new Activates attack: lasts -1s
> - new Attack (Grapple): camo ✗ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 99,999s
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce ∞
> - new MoabTakedown: speed 150 · increase Moab Bloon Worth yes · multiplier 2 · destroy Bloon Radius 6
> - new TravelTowardsEmitTower: lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
> - new LinearTravel: force Collision On Snap yes · speed 2000 · lasts ∞s
> - new TargetGrapplable: hooks 6 · zomg Hooks Required 3 · bad Hooks Required ∞
> - new FilterWithTags: inclusive yes
> - loses Ability (MOAB Takedown)
> - loses Activates attack
> - loses Attack (Grapple)
> - loses Weapon
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses MoabTakedown
> - loses TravelTowardsEmitTower
> - loses LinearTravel
> - loses TargetGrapplable
> - loses FilterWithTags
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon (Weapon Grape Shot Primary)** cooldown 0.8775s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 8 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
> >       - **Bonus damage (Ceramic)** +4 damage vs Ceramic
> >     - **FireAlternateWeapon** weapon Id 2
> >   - **Weapon (Weapon Grape Shot Secondary)** cooldown 0.05s
> >     - **Emission** spread 90° · count 5
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 1
> >       - **Damage** damage 8 · can't damage Purple
> >       - **Travel** speed 200 · lasts 0.5s
> >       - **Applies to bloon** layers ∞ · lasts 3.1s
> >         - **Damage over time** damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
> >       - **Bonus damage (Ceramic)** +4 damage vs Ceramic
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 2
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 49
> >   - **Weapon (Weapon Cannon Arc Primary)** cooldown 0.845s
> >     - **Emission** spread 75° · count 3
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 3 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >           - **Bonus damage (Moabs)** +8 damage vs Moabs
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 6 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >           - **Bonus damage (Moabs)** +3 damage vs Moabs
> >         - **Emission** spread 360° · count 8
> >     - **FireAlternateWeapon** weapon Id 4
> >   - **Weapon (Weapon Cannon Arc Secondary)** cooldown 0.05s
> >     - **Emission** spread 75° · count 3
> >       - **EmissionArcRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Travel** speed 200 · lasts 0.6s
> >         - **Projectile (Explosion)** pierce 20
> >           - **Damage** damage 3 · can't damage Black
> >           - **Lifetime** lasts 0.05s
> >           - **Bonus damage (Moabs)** +8 damage vs Moabs
> >       - **On hit (frag)** pass On Collided With yes
> >         - **Projectile (Frag)** max pierce 1 · pierce 1
> >           - **Damage** damage 6 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1667s
> >           - **Bonus damage (Moabs)** +3 damage vs Moabs
> >         - **Emission** spread 360° · count 8
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 4
> >     - **FilterTargetAngleFilter** field Of View 75 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 68
> > - **Ability (ZOMG Takedown)** cooldown 30s
> >   - **Activates attack** lasts -1s
> >     - **Attack (Grapple)** camo ✗ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 99,999s
> >           - **EmissionRotationOffTowerDirection** offset Rotation 90
> >         - **Projectile** pierce ∞
> >           - **MoabTakedown** speed 150 · increase Moab Bloon Worth yes · multiplier 2 · destroy Bloon Radius 6
> >           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
> >           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
> >       - **TargetGrapplable** hooks 6 · zomg Hooks Required 3 · bad Hooks Required ∞
> >           - **EmissionRotationOffTowerDirection** offset Rotation 90
> >         - **FilterWithTags** inclusive yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Long Range · $200
> ![[BTD6 Monkey Buccaneer 0-0-1.png|100]]
> *Much longer range, and projectiles fly faster and pierce more.*
> E $170 · H $215 · I $240 · XP 150 · total $600
>
> **Changes**
> - range +11 (60→71)
> - pierce +2 (4→6)
> - speed +50 (200→250)
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 71
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56

> [!info]- 2 · Crow's Nest · $350
> ![[BTD6 Monkey Buccaneer 0-0-2.png|100]]
> *Allows the ship to hit Camo Bloons.*
> E $300 · H $380 · I $420 · XP 600 · total $950
>
> **Changes**
> - camo ✓
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 71
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56

> [!info]- 3 · Merchantman · $2,400
> ![[BTD6 Monkey Buccaneer 0-0-3.png|100]]
> *Generates cash each round automatically, and deals more damage when over 10,000 saved cash.*
> E $2,040 · H $2,590 · I $2,880 · XP 3,100 · total $3,350
>
> **Changes**
> - new DamageModifierForCashAmount: damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new PerRoundCashBonusTower: cash Per Round 200 · lasts 1s
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 71
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **DamageModifierForCashAmount** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **DamageModifierForCashAmount** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 56
> > - **PerRoundCashBonusTower** cash Per Round 200 · lasts 1s

> [!info]- 4 · Favored Trades · $5,500
> ![[BTD6 Monkey Buccaneer 0-0-4.png|100]]
> *Attacks faster and deals more damage when over 50,000 saved cash. Generates lots of money per round. Monkeys in radius have increased sell value.*
> E $4,675 · H $5,940 · I $6,600 · XP 10,000 · total $8,850
>
> **Changes**
> - cooldown -50% (1→0.5s)
> - new DamageModifierForCashAmount (Projectile): damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new DamageModifierForCashAmount (Projectile) #2: damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −30 (56→26)
> - PerRoundCashBonusTower: cash Per Round +300 (200→500)
> - new CashbackZone: max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3
> - loses DamageModifierForCashAmount
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 71
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 0.5s
> >       - **EmissionRotationOffTowerDirection** offset Rotation 90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >       - **EmissionRotationOffTowerDirection** offset Rotation -90
> >     - **Projectile** pierce 6
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 26
> > - **PerRoundCashBonusTower** cash Per Round 500 · lasts 1s
> > - **CashbackZone** max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3

> [!info]- 5 · Trade Empire · $23,000
> ![[BTD6 Monkey Buccaneer 0-0-5.png|100]]
> *Generates more cash per round. Grants up to 20 Merchantmen bonus damage and an income bonus that increases with every Merchantman owned up to 20 times.*
> E $19,550 · H $24,840 · I $27,600 · XP 40,000 · total $31,850
>
> **Changes**
> - damage +1 (1→2)
> - new Bonus damage (Ceramic): +1 damage vs Ceramic
> - new Bonus damage (Moabs): +1 damage vs Moabs
> - PerRoundCashBonusTower: cash Per Round +300 (500→800)
> - new TradeEmpireBuff: max Stack Size 20 · cash Per Round Per Mechantship 10 · cash Per Round Per Favoured Trades 20 · max Merchantman Cap Bonus 20 · damage Buff 1 · ceramic Damage Buff 1 · moab Damage Buff 1
> - loses EmissionRotationOffTowerDirection
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 71
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 0.5s
> >     - **Projectile** pierce 6
> >       - **Damage** damage 2 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs
> >       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> >     - **FireAlternateWeapon** weapon Id 1
> >   - **Weapon (Weapon Secondary)** cooldown 0.05s
> >     - **Projectile** pierce 6
> >       - **Damage** damage 2 · can't damage Lead, Frozen
> >       - **Travel** speed 250 · lasts 0.6s
> >       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
> >       - **Bonus damage (Moabs)** +1 damage vs Moabs
> >       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> >       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> >     - **FireWhenAlternateWeaponIsReady** weapon Id 1
> >     - **FilterTargetAngleFilter** field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 26
> > - **PerRoundCashBonusTower** cash Per Round 800 · lasts 1s
> > - **TradeEmpireBuff** max Stack Size 20 · cash Per Round Per Mechantship 10 · cash Per Round Per Favoured Trades 20 · max Merchantman Cap Bonus 20 · damage Buff 1 · ceramic Damage Buff 1 · moab Damage Buff 1
> > - **CashbackZone** max Stack Size 3 · cashback Zone Multiplier 0.04 · cashback Max Percent 0.95 · group Name Buccaneer · max Stacks 3

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Faster Shooting → Double Shot → Destroyer → Aircraft Carrier → Carrier Flagship

| Tier | + Grape Shot (x-1-0) | + Hot Shot (x-2-0) | + Long Range (x-0-1) | + Crow's Nest (x-0-2) |
|---|---|---|---|---|
| **1** Faster Shooting | new Weapon (Weapon Grape Shot Primary): cooldown 1.012s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +6 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 1.012s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Purple<br>*… +8 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250) |
| **2** Double Shot | new Weapon (Weapon Grape Shot Primary): cooldown 1.012s<br>new Emission: spread 90° · count 6<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +6 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 1.012s<br>new Emission: spread 90° · count 6<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Purple<br>*… +8 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250) |
| **3** Destroyer | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +6 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Purple<br>*… +8 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250) |
| **4** Aircraft Carrier | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Lead, Frozen<br>new Travel: speed 200 · lasts 0.5s<br>*… +5 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Purple<br>new Travel: speed 200 · lasts 0.5s<br>*… +7 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>lifespan −NaN (NaN→NaN) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>lifespan −NaN (NaN→NaN) |
| **5** Carrier Flagship | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Lead, Frozen<br>new Travel: speed 200 · lasts 0.5s<br>*… +5 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s<br>new Emission: spread 90° · count 6<br>new Projectile: pierce 1<br>new Damage: damage 1 · can't damage Purple<br>new Travel: speed 200 · lasts 0.5s<br>*… +7 more, see below* | range +11 (60→71)<br>pierce +2 (7→9)<br>speed +50 (200→250)<br>lifespan −NaN (NaN→NaN) | range +11 (60→71)<br>camo ✓<br>pierce +2 (7→9)<br>speed +50 (200→250)<br>lifespan −NaN (NaN→NaN) |

> [!abstract]- All changes of the long crosspaths · path 1
> **1-1-0** vs 1-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.012s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 57
>
> **1-2-0** vs 1-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.012s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 200 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 57
>
> **2-1-0** vs 2-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.012s
> - new Emission: spread 90° · count 6
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 57
>
> **2-2-0** vs 2-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.012s
> - new Emission: spread 90° · count 6
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 200 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 57
>
> **3-1-0** vs 3-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
>
> **3-2-0** vs 3-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 200 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
>
> **4-1-0** vs 4-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
> - lifespan −NaN (NaN→NaN)
>
> **4-2-0** vs 4-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 200 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 4 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
> - lifespan −NaN (NaN→NaN)
>
> **5-1-0** vs 5-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 200 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
> - lifespan −NaN (NaN→NaN)
>
> **5-2-0** vs 5-0-0
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.2025s
> - new Emission: spread 90° · count 6
> - new Projectile: pierce 1
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 200 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 9
> - lifespan −NaN (NaN→NaN)

### Path 2 · Grape Shot → Hot Shot → Cannon Ship → Monkey Pirates → Pirate Lord

| Tier | + Faster Shooting (1-x-0) | + Double Shot (2-x-0) | + Long Range (0-x-1) | + Crow's Nest (0-x-2) |
|---|---|---|---|---|
| **1** Grape Shot | cooldown -25% (1→0.75s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57) | cooldown -25% (1→0.75s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>*… +4 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>pierce +1 (1→2) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>pierce +1 (1→2) |
| **2** Hot Shot | cooldown -25% (1→0.75s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57) | cooldown -25% (1→0.75s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>*… +4 more, see below* | range +11 (60→71)<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>pierce +1 (1→2) | range +11 (60→71)<br>camo ✓<br>pierce +2 (4→6)<br>speed +50 (200→250)<br>pierce +1 (1→2) |
| **3** Cannon Ship | Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)<br>Weapon (Weapon Cannon Primary): cooldown -25% (1.3→0.975s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (75→55)<br>loses Weapon (Weapon Secondary)<br>*… +6 more, see below* | Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>Emission: count +1 (5→6)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)<br>Weapon (Weapon Cannon Primary): cooldown -25% (1.3→0.975s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (75→55)<br>*… +7 more, see below* | range +11 (60→71)<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>Projectile (Frag): max pierce +1 (1→2)<br>*… +8 more, see below* | range +11 (60→71)<br>camo ✓<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>*… +9 more, see below* |
| **4** Monkey Pirates | Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)<br>Weapon (Weapon Cannon Arc Primary): cooldown -25% (1.3→0.975s) | Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)<br>Emission: count +1 (5→6)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)<br>Weapon (Weapon Cannon Arc Primary): cooldown -25% (1.3→0.975s) | range +11 (60→71)<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>Projectile (Frag): max pierce +1 (1→2)<br>Projectile (Frag): pierce +1 (1→2) | range +11 (60→71)<br>camo ✓<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>*… +3 more, see below* |
| **5** Pirate Lord | Weapon (Weapon Grape Shot Primary): cooldown -25% (0.8775→0.6581s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −13 (49→36)<br>Weapon (Weapon Cannon Arc Primary): cooldown -25% (0.845→0.6338s) | Weapon (Weapon Grape Shot Primary): cooldown -25% (0.8775→0.6581s)<br>Emission: count +1 (5→6)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −13 (49→36)<br>Weapon (Weapon Cannon Arc Primary): cooldown -25% (0.845→0.6338s) | range +11 (60→71)<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>Projectile (Frag): max pierce +1 (1→2)<br>Projectile (Frag): pierce +1 (1→2) | range +11 (60→71)<br>camo ✓<br>pierce +1 (1→2)<br>speed +50 (200→250)<br>Projectile (Explosion): pierce +10 (20→30)<br>*… +3 more, see below* |

> [!abstract]- All changes of the long crosspaths · path 2
> **2-1-0** vs 0-1-0
> - cooldown -25% (1→0.75s)
> - new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new EmissionRotationOffTowerDirection: offset Rotation -90
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)
> - Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)
> - Emission: count +1 (5→6)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)
> - loses EmissionRotationOffTowerDirection
>
> **2-2-0** vs 0-2-0
> - cooldown -25% (1→0.75s)
> - new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5
> - new EmissionRotationOffTowerDirection: offset Rotation 90
> - new EmissionRotationOffTowerDirection: offset Rotation -90
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)
> - Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)
> - Emission: count +1 (5→6)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)
> - loses EmissionRotationOffTowerDirection
>
> **1-3-0** vs 0-3-0
> - Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)
> - Weapon (Weapon Cannon Primary): cooldown -25% (1.3→0.975s)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (75→55)
> - loses Weapon (Weapon Secondary)
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireWhenAlternateWeaponIsReady
> - loses FilterTargetAngleFilter
>
> **2-3-0** vs 0-3-0
> - Weapon (Weapon Grape Shot Primary): cooldown -25% (1.35→1.012s)
> - Emission: count +1 (5→6)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (77→57)
> - Weapon (Weapon Cannon Primary): cooldown -25% (1.3→0.975s)
> - FilterTargetAngleFilter: min Time Between Filter Targets Frames −20 (75→55)
> - loses Weapon (Weapon Secondary)
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireWhenAlternateWeaponIsReady
> - loses FilterTargetAngleFilter
>
> **0-3-1** vs 0-3-0
> - range +11 (60→71)
> - pierce +1 (1→2)
> - speed +50 (200→250)
> - Projectile (Explosion): pierce +10 (20→30)
> - Projectile (Frag): max pierce +1 (1→2)
> - Projectile (Frag): pierce +1 (1→2)
> - loses Weapon (Weapon Secondary)
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireWhenAlternateWeaponIsReady
> - loses FilterTargetAngleFilter
>
> **0-3-2** vs 0-3-0
> - range +11 (60→71)
> - camo ✓
> - pierce +1 (1→2)
> - speed +50 (200→250)
> - Projectile (Explosion): pierce +10 (20→30)
> - Projectile (Frag): max pierce +1 (1→2)
> - Projectile (Frag): pierce +1 (1→2)
> - loses Weapon (Weapon Secondary)
> - loses EmissionRotationOffTowerDirection
> - loses Projectile
> - loses Damage
> - loses Travel
> - loses FireWhenAlternateWeaponIsReady
> - loses FilterTargetAngleFilter
>
> **0-4-2** vs 0-4-0
> - range +11 (60→71)
> - camo ✓
> - pierce +1 (1→2)
> - speed +50 (200→250)
> - Projectile (Explosion): pierce +10 (20→30)
> - Projectile (Frag): max pierce +1 (1→2)
> - Projectile (Frag): pierce +1 (1→2)
> - Attack (Grapple): camo ✓
>
> **0-5-2** vs 0-5-0
> - range +11 (60→71)
> - camo ✓
> - pierce +1 (1→2)
> - speed +50 (200→250)
> - Projectile (Explosion): pierce +10 (20→30)
> - Projectile (Frag): max pierce +1 (1→2)
> - Projectile (Frag): pierce +1 (1→2)
> - Attack (Grapple): camo ✓

### Path 3 · Long Range → Crow's Nest → Merchantman → Favored Trades → Trade Empire

| Tier | + Faster Shooting (1-0-x) | + Double Shot (2-0-x) | + Grape Shot (0-1-x) | + Hot Shot (0-2-x) |
|---|---|---|---|---|
| **1** Long Range | cooldown -25% (1→0.75s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41) | cooldown -25% (1→0.75s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>loses EmissionRotationOffTowerDirection | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +6 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Purple<br>*… +8 more, see below* |
| **2** Crow's Nest | cooldown -25% (1→0.75s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41) | cooldown -25% (1→0.75s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>loses EmissionRotationOffTowerDirection | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +6 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Purple<br>*… +8 more, see below* |
| **3** Merchantman | cooldown -25% (1→0.75s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41) | cooldown -25% (1→0.75s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −15 (56→41)<br>loses EmissionRotationOffTowerDirection | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +7 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 1.35s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Purple<br>*… +9 more, see below* |
| **4** Favored Trades | cooldown -25% (0.5→0.375s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −7 (26→19) | cooldown -25% (0.5→0.375s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>new EmissionRotationOffTowerDirection: offset Rotation 90<br>new EmissionRotationOffTowerDirection: offset Rotation -90<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −7 (26→19)<br>loses EmissionRotationOffTowerDirection | new Weapon (Weapon Grape Shot Primary): cooldown 0.75s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Lead, Frozen<br>*… +8 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 0.75s<br>new Emission: spread 90° · count 5<br>new EmissionArcRotationOffTowerDirection: offset Rotation 90<br>new Projectile: pierce 2<br>new Damage: damage 1 · can't damage Purple<br>*… +10 more, see below* |
| **5** Trade Empire | cooldown -25% (0.5→0.375s)<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −7 (26→19) | cooldown -25% (0.5→0.375s)<br>new ParallelEmission: spread Length 3 · count 2 · offset Start -1.5<br>FilterTargetAngleFilter: min Time Between Filter Targets Frames −7 (26→19) | new Weapon (Weapon Grape Shot Primary): cooldown 0.75s<br>new Emission: spread 90° · count 5<br>new Projectile: pierce 2<br>new Damage: damage 2 · can't damage Lead, Frozen<br>new Travel: speed 250 · lasts 0.5s<br>*… +8 more, see below* | new Weapon (Weapon Grape Shot Primary): cooldown 0.75s<br>new Emission: spread 90° · count 5<br>new Projectile: pierce 2<br>new Damage: damage 2 · can't damage Purple<br>new Travel: speed 250 · lasts 0.5s<br>*… +10 more, see below* |

> [!abstract]- All changes of the long crosspaths · path 3
> **0-1-1** vs 0-0-1
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 250 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-2-1** vs 0-0-1
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 250 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-1-2** vs 0-0-2
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 250 · lasts 0.5s
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-2-2** vs 0-0-2
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 250 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-1-3** vs 0-0-3
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 250 · lasts 0.5s
> - new DamageModifierForCashAmount: damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-2-3** vs 0-0-3
> - new Weapon (Weapon Grape Shot Primary): cooldown 1.35s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 250 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 2 · can't damage Purple · every 1.5 · is Fire Based yes
> - new DamageModifierForCashAmount: damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 77
>
> **0-1-4** vs 0-0-4
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.75s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 250 · lasts 0.5s
> - new DamageModifierForCashAmount (Projectile): damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new DamageModifierForCashAmount (Projectile) #2: damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41
>
> **0-2-4** vs 0-0-4
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.75s
> - new Emission: spread 90° · count 5
> - new EmissionArcRotationOffTowerDirection: offset Rotation 90
> - new Projectile: pierce 2
> - new Damage: damage 1 · can't damage Purple
> - new Travel: speed 250 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 4 · can't damage Purple · every 1.5 · is Fire Based yes
> - new DamageModifierForCashAmount (Projectile): damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new DamageModifierForCashAmount (Projectile) #2: damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new EmissionArcRotationOffTowerDirection: offset Rotation -90
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41
>
> **0-1-5** vs 0-0-5
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.75s
> - new Emission: spread 90° · count 5
> - new Projectile: pierce 2
> - new Damage: damage 2 · can't damage Lead, Frozen
> - new Travel: speed 250 · lasts 0.5s
> - new Bonus damage (Ceramic): +1 damage vs Ceramic
> - new Bonus damage (Moabs): +1 damage vs Moabs
> - new DamageModifierForCashAmount (Projectile): damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new DamageModifierForCashAmount (Projectile) #2: damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41
>
> **0-2-5** vs 0-0-5
> - new Weapon (Weapon Grape Shot Primary): cooldown 0.75s
> - new Emission: spread 90° · count 5
> - new Projectile: pierce 2
> - new Damage: damage 2 · can't damage Purple
> - new Travel: speed 250 · lasts 0.5s
> - new Applies to bloon: layers ∞ · lasts 3.1s
> - new Damage over time: damage 9 · can't damage Purple · every 1.5 · is Fire Based yes
> - new Bonus damage (Ceramic): +1 damage vs Ceramic
> - new Bonus damage (Moabs): +1 damage vs Moabs
> - new DamageModifierForCashAmount (Projectile): damage Multiplier 2 · cash Threshold 10,000 · stack Id merchant_cash_scale
> - new DamageModifierForCashAmount (Projectile) #2: damage Multiplier 3 · cash Threshold 50,000 · stack Id merchant_cash_scale
> - new FireAlternateWeapon: weapon Id 2
> - new Weapon (Weapon Grape Shot Secondary): cooldown 0.05s
> - new FireWhenAlternateWeaponIsReady: weapon Id 2
> - new FilterTargetAngleFilter: field Of View 90 · base Tower Rotation Offset -90 · share Filter Targets yes · min Time Between Filter Targets Frames 41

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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>           - **Damage** damage 60 · pops all types
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Moabs)** +60 damage vs Moabs
>           - **Bonus damage (Boss)** +80 damage vs Boss
>   - **Weapon (WeaponGrapeShot)** cooldown 0.25s
>     - **Emission** spread 90° · count 6
>     - **Projectile** pierce 10
>       - **Damage** damage 25 · pops all types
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
>       - **Weapon** cooldown 99,999s
>         - **Projectile** pierce ∞
>           - **MoabTakedown** speed 150 · multiplier 2 · destroy Bloon Radius 6
>           - **TravelTowardsEmitTower** lock Rotation yes · lasts 6.667s · range 1000 · speed 150 · delayed Activation yes
>           - **LinearTravel** force Collision On Snap yes · speed 2000 · lasts ∞s
>       - **TargetGrapplable** hooks 1 · zomg Hooks Required 1 · bad Hooks Required 1
>         - **FilterOutTag** tag Boss
