---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 850
cost_hard: 920
range: "global"
damage: 1
pierce: 1
cooldown: 0.2
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Focused Firing
  - Laser Shock
  - Laser Cannon
  - Plasma Accelerator
  - Ray of Doom
path_2:
  - Advanced Targeting
  - Faster Barrel Spin
  - Hydra Rocket Pods
  - Rocket Storm
  - M.A.D
path_3:
  - Faster Swivel
  - Powerful Darts
  - Buckshot
  - Bloon Area Denial System
  - Bloon Exclusion Zone
paragon: ""
---

# Dartling Gunner

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Uses a dart-shooting machine-gun. Aims wherever you point on the screen.*
> **Cost** **$850** · E $725 · H $920 · I $1,020 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** global · **Damage** 1 · **Pierce** 1 · **Cooldown** 0.2s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 20
- **Attack** camo ✗ · range ∞
  - **Weapon** cooldown 0.2s
    - **Emission** spread 23° · count 1 · speed Multiplier Min 1 · speed Multiplier Max 1
    - **Projectile** pierce 1
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 350 · lasts 1.143s
  - **TargetPointer** custom Name Normal
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Focused Firing $300 → Laser Shock $900 → Laser Cannon $3,000 → Plasma Accelerator $11,750 → Ray of Doom $75,000
  total for 500: $91,800
- **Path 2** Advanced Targeting $250 → Faster Barrel Spin $950 → Hydra Rocket Pods $4,500 → Rocket Storm $5,000 → M.A.D $65,000
  total for 050: $76,550
- **Path 3** Faster Swivel $150 → Powerful Darts $1,200 → Buckshot $3,000 → Bloon Area Denial System $12,000 → Bloon Exclusion Zone $58,000
  total for 005: $75,200
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Focused Firing**
**$300** · E $255 · H $325 · I $360
Total $1,150 · XP to unlock 150
*Increases accuracy of the Dartling Gun.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Emission**: spread 23° → spread 9.2°
- **Attack › Weapon › Projectile › Travel**: lasts 1.143s → lasts 1.6s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Laser Shock**
**$900** · E $765 · H $970 · I $1,080
Total $2,050 · XP to unlock 600
*Laser tipped shots shock Bloons into popping again 1 second after being struck.*
%% col-break:68 %%
**Changes** (200)
- new **Attack › Weapon › Projectile › Applies to bloon**: layers ∞ · lasts 1s · cascade Mutators yes
- new **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 1 · can't damage Lead, Frozen · every 0.95
- new **Attack › Weapon › Projectile › DamageModifierForBloonState**: bloon State LaserShock1,LaserShock2,LaserShock3,LaserShock4 · bloon States LaserShock1, LaserShock2, LaserShock3, LaserShock4 · damage Multiplier 1 · damage Additive 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Laser Cannon**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $5,050 · XP to unlock 2,600
*Rapidly fires much more powerful laser blasts that can pop Frozen Bloons, and deal increased MOAB damage.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 6
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2 · can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack › Weapon › Projectile › Travel**: speed 350 → speed 500 · lasts 1.6s → lasts 1.12s
- **Attack › Weapon › Projectile › Applies to bloon**: lasts 1s → lasts 2s
- **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: can't damage Lead, Frozen → can't damage Lead, Purple
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +2 damage vs Moabs

> [!abstract]- Full stats at 300
> - **Tower** range 20
> - **Attack** camo ✗ · range ∞
>   - **Weapon** cooldown 0.2s
>     - **Emission** spread 9.2° · count 1 · speed Multiplier Min 1 · speed Multiplier Max 1
>     - **Projectile** pierce 6
>       - **Damage** damage 2 · can't damage Lead, Purple
>       - **Travel** speed 500 · lasts 1.12s
>       - **Applies to bloon** layers ∞ · lasts 2s · cascade Mutators yes
>         - **Damage over time** damage 1 · can't damage Lead, Purple · every 0.95
>       - **DamageModifierForBloonState** bloon State LaserShock1,LaserShock2,LaserShock3,LaserShock4 · bloon States LaserShock1, LaserShock2, LaserShock3, LaserShock4 · damage Multiplier 1 · damage Additive 1
>       - **Bonus damage (Moabs)** +2 damage vs Moabs
>   - **TargetPointer** custom Name Normal
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Plasma Accelerator**
**$11,750** · E $9,990 · H $12,690 · I $14,100
Total $16,800 · XP to unlock 12,500
*Concentrates a powerful beam of energy to a single point.*
%% col-break:68 %%
**Changes** (400)
- new **Attack › Weapon › LineProjectileEmission**: use Target As End Point yes · dont Use Tower Position yes · use Tower Rotation yes · use Length Speed yes · length Speed 360 · length Per Frame 6 · end Projectile Shares Pierce yes
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd)**: pierce 50
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Damage**: damage 2 · can't damage Purple
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Lifetime**: lasts 0.06s
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Bonus damage (Moabs)**: +10 damage vs Moabs
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Applies to bloon**: layers ∞ · lasts 5s · cascade Mutators yes
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Applies to bloon › Damage over time**: damage 1 · can't damage Purple · every 0.95
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › DamageModifierForBloonState**: bloon State LaserShock3 · bloon States LaserShock3 · damage Multiplier 1 · damage Additive 1
- **Attack › Weapon › Projectile**: pierce 6 → pierce 50
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 1 · can't damage Lead, Purple → can't damage Purple
- new **Attack › Weapon › Projectile › Lifetime**: lasts 0.05s
- **Attack › Weapon › Projectile › Applies to bloon**: lasts 2s → lasts 5s
- **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: can't damage Lead, Purple → can't damage Purple
- removed **Attack › Weapon › Emission**
- removed **Attack › Weapon › Projectile › Travel**
- removed **Attack › Weapon › Projectile › Bonus damage (Moabs)**

> [!abstract]- Full stats at 400
> - **Tower** range 20
> - **Attack** camo ✗ · range ∞
>   - **Weapon** cooldown 0.2s
>     - **LineProjectileEmission** use Target As End Point yes · dont Use Tower Position yes · use Tower Rotation yes · use Length Speed yes · length Speed 360 · length Per Frame 6 · end Projectile Shares Pierce yes
>       - **Projectile (ProjectileAtEnd)** pierce 50
>         - **Damage** damage 2 · can't damage Purple
>         - **Lifetime** lasts 0.06s
>         - **Bonus damage (Moabs)** +10 damage vs Moabs
>         - **Applies to bloon** layers ∞ · lasts 5s · cascade Mutators yes
>           - **Damage over time** damage 1 · can't damage Purple · every 0.95
>         - **DamageModifierForBloonState** bloon State LaserShock3 · bloon States LaserShock3 · damage Multiplier 1 · damage Additive 1
>     - **Projectile** pierce 50
>       - **Damage** damage 1 · can't damage Purple
>       - **Lifetime** lasts 0.05s
>       - **Applies to bloon** layers ∞ · lasts 5s · cascade Mutators yes
>         - **Damage over time** damage 1 · can't damage Purple · every 0.95
>       - **DamageModifierForBloonState** bloon State LaserShock1,LaserShock2,LaserShock3,LaserShock4 · bloon States LaserShock1, LaserShock2, LaserShock3, LaserShock4 · damage Multiplier 1 · damage Additive 1
>   - **TargetPointer** custom Name Normal
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Ray of Doom**
**$75,000** · E $63,750 · H $81,000 · I $90,000
Total $91,800 · XP to unlock 75,000
*Creates a solid line of annihilation. You can erase most Bloons at your leisure.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon › LineProjectileEmission**: ~~use Target As End Point yes~~ · ~~use Tower Rotation yes~~
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit)**: max pierce 1 · pierce 1
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit) › Damage**: damage 140
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit) › Applies to bloon**: layers ∞ · lasts 30s · cascade Mutators yes
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit) › Applies to bloon › Damage over time**: damage 20 · every 0.95
- new **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileInitialHit) › DamageModifierForBloonState**: bloon State LaserShock4 · bloon States LaserShock4 · damage Multiplier 1 · damage Additive 20
- **Attack › Weapon › Projectile**: pierce 50 → pierce 999
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 30 · ~~can't damage Purple~~
- **Attack › Weapon › Projectile › Applies to bloon**: lasts 5s → lasts 30s
- **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 1 → damage 20 · ~~can't damage Purple~~
- **Attack › Weapon › Projectile › DamageModifierForBloonState**: damage Additive 1 → damage Additive 20
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd)**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Damage**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Lifetime**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Bonus damage (Moabs)**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Applies to bloon**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › Applies to bloon › Damage over time**
- removed **Attack › Weapon › LineProjectileEmission › Projectile (ProjectileAtEnd) › DamageModifierForBloonState**

> [!abstract]- Full stats at 500
> - **Tower** range 20
> - **Attack** camo ✗ · range ∞
>   - **Weapon** cooldown 0.2s
>     - **LineProjectileEmission** dont Use Tower Position yes · use Length Speed yes · length Speed 360 · length Per Frame 6 · end Projectile Shares Pierce yes
>       - **Projectile (ProjectileInitialHit)** max pierce 1 · pierce 1
>         - **Damage** damage 140
>         - **Lifetime** lasts 0.05s
>         - **Applies to bloon** layers ∞ · lasts 30s · cascade Mutators yes
>           - **Damage over time** damage 20 · every 0.95
>         - **DamageModifierForBloonState** bloon State LaserShock4 · bloon States LaserShock4 · damage Multiplier 1 · damage Additive 20
>     - **Projectile** pierce 999
>       - **Damage** damage 30
>       - **Lifetime** lasts 0.05s
>       - **Applies to bloon** layers ∞ · lasts 30s · cascade Mutators yes
>         - **Damage over time** damage 20 · every 0.95
>       - **DamageModifierForBloonState** bloon State LaserShock1,LaserShock2,LaserShock3,LaserShock4 · bloon States LaserShock1, LaserShock2, LaserShock3, LaserShock4 · damage Multiplier 1 · damage Additive 20
>   - **TargetPointer** custom Name Normal
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Advanced Targeting**
**$250** · E $215 · H $270 · I $300
Total $1,100 · XP to unlock 130
*Allows Dartling Gunner to hit Camo Bloons.*
%% col-break:68 %%
**Changes** (010)
- **Attack**: camo ✗ → camo ✓
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Faster Barrel Spin**
**$950** · E $810 · H $1,025 · I $1,140
Total $2,050 · XP to unlock 700
*Makes gun fire much faster.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon**: cooldown 0.2s → cooldown 0.132s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Hydra Rocket Pods**
**$4,500** · E $3,825 · H $4,860 · I $5,400
Total $6,550 · XP to unlock 2,700
*Shoots depleted bloontonium missiles that can damage all Bloon types and trigger multiple explosions.*
%% col-break:68 %%
**Changes** (030)
- **Attack › Weapon › Emission**: projectile Count 1 · rotate Projectile With Tower yes · random Rotation Cone 23 · spread Projectiles Across Markers yes · ~~spread 23°~~ · ~~count 1~~ · ~~speed Multiplier Min 1~~ · ~~speed Multiplier Max 1~~
- **Attack › Weapon › Projectile**: pierce 1 → pierce 6
- new **Attack › Weapon › Projectile › CollideExtraPierceReduction**: extra Amount 1 · destroy Projectile If Pierce Not Enough yes
- new **Attack › Weapon › Projectile › On pierce used up**: pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Blast)**: pierce 6
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Blast) › Damage**: damage 2
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- new **Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast)**: pierce 6
- new **Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Damage**: damage 2
- new **Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- removed **Attack › Weapon › Projectile › Damage**

> [!abstract]- Full stats at 030
> - **Tower** range 20
> - **Attack** camo ✓ · range ∞
>   - **Weapon** cooldown 0.132s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · random Rotation Cone 23 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 6
>       - **Travel** speed 350 · lasts 1.143s
>       - **CollideExtraPierceReduction** extra Amount 1 · destroy Projectile If Pierce Not Enough yes
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (Blast)** pierce 6
>           - **Damage** damage 2
>           - **Lifetime** use Round Time yes · lasts 0.05s
>         - **Projectile (Blast)** pierce 6
>           - **Damage** damage 2
>           - **Lifetime** use Round Time yes · lasts 0.05s
>   - **TargetPointer** custom Name Normal
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Rocket Storm**
**$5,000** · E $4,250 · H $5,400 · I $6,000
Total $11,550 · XP to unlock 14,000
*Rocket Storm ability: Launches a powerful storm of rockets in a wide cone.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon › Projectile**: pierce 6 → pierce 8
- **Attack › Weapon › Projectile › On pierce used up › Projectile (Blast)**: pierce 6 → pierce 8
- **Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast)**: pierce 6 → pierce 8
- new **Ability (RocketStorm)**: cooldown 45s
- new **Ability (RocketStorm) › Activates attack**: lasts 7.5s
- new **Ability (RocketStorm) › Activates attack › Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon**: cooldown 0.5s
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Emission**: spread 90° · count 10 · speed Multiplier Min 1 · speed Multiplier Max 1 · use Main Attack Rotation yes
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › TravelCurvy**: speed 350 · lasts 1.143s · max Turn Angle 45 · turn Rate 720
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast)**: pierce 8
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Damage**: damage 5
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast)**: pierce 8
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Damage**: damage 5
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- new **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Bonus damage (Ceramic)**: +1 damage vs Ceramic

> [!abstract]- Full stats at 040
> - **Tower** range 20
> - **Attack** camo ✓ · range ∞
>   - **Weapon** cooldown 0.132s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · random Rotation Cone 23 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 8
>       - **Travel** speed 350 · lasts 1.143s
>       - **CollideExtraPierceReduction** extra Amount 1 · destroy Projectile If Pierce Not Enough yes
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (Blast)** pierce 8
>           - **Damage** damage 2
>           - **Lifetime** use Round Time yes · lasts 0.05s
>         - **Projectile (Blast)** pierce 8
>           - **Damage** damage 2
>           - **Lifetime** use Round Time yes · lasts 0.05s
>   - **TargetPointer** custom Name Normal
> - **Ability (RocketStorm)** cooldown 45s
>   - **Activates attack** lasts 7.5s
>     - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 0.5s
>         - **Emission** spread 90° · count 10 · speed Multiplier Min 1 · speed Multiplier Max 1 · use Main Attack Rotation yes
>         - **Projectile** max pierce 1 · pierce 1
>           - **TravelCurvy** speed 350 · lasts 1.143s · max Turn Angle 45 · turn Rate 720
>             - **Projectile (Blast)** pierce 8
>               - **Damage** damage 5
>               - **Lifetime** use Round Time yes · lasts 0.05s
>               - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>             - **Projectile (Blast)** pierce 8
>               - **Damage** damage 5
>               - **Lifetime** use Round Time yes · lasts 0.05s
>               - **Bonus damage (Ceramic)** +1 damage vs Ceramic
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · M.A.D**
**$65,000** · E $55,250 · H $70,200 · I $78,000
Total $76,550 · XP to unlock 60,000
*MOAB Assured Destroyer. Slower firing mega missiles deal extreme damage to MOAB-class Bloons.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon**: cooldown 0.132s → cooldown 0.396s
- **Attack › Weapon › Projectile**: pierce 8 → pierce 20
- **Attack › Weapon › Projectile › On pierce used up › Projectile (Blast) › Damage**: damage 2 → damage 3
- **Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Damage**: damage 2 → damage 3
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +450 damage vs Moabs
- new **Ability (RocketStormMAD)**: cooldown 45s
- new **Ability (RocketStormMAD) › Activates attack**: lasts 7.5s
- new **Ability (RocketStormMAD) › Activates attack › Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon**: cooldown 0.5s
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Emission**: spread 90° · count 10 · speed Multiplier Min 1 · speed Multiplier Max 1 · use Main Attack Rotation yes
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › TravelCurvy**: speed 350 · lasts 1.143s · max Turn Angle 45 · turn Rate 720
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast)**: pierce 18
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Damage**: damage 5
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Bonus damage (Moabs)**: +250 damage vs Moabs
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast)**: pierce 18
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Damage**: damage 5
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Lifetime**: use Round Time yes · lasts 0.05s
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Bonus damage (Moabs)**: +250 damage vs Moabs
- new **Ability (RocketStormMAD) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- removed **Ability (RocketStorm)**
- removed **Ability (RocketStorm) › Activates attack**
- removed **Ability (RocketStorm) › Activates attack › Attack**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Emission**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › TravelCurvy**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast)**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Damage**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Lifetime**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › CreateProjectileOnBlockerCollide › Projectile (Blast) › Bonus damage (Ceramic)**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast)**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Damage**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Lifetime**
- removed **Ability (RocketStorm) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Blast) › Bonus damage (Ceramic)**

> [!abstract]- Full stats at 050
> - **Tower** range 20
> - **Attack** camo ✓ · range ∞
>   - **Weapon** cooldown 0.396s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · random Rotation Cone 23 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 20
>       - **Travel** speed 350 · lasts 1.143s
>       - **CollideExtraPierceReduction** extra Amount 1 · destroy Projectile If Pierce Not Enough yes
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (Blast)** pierce 8
>           - **Damage** damage 3
>           - **Lifetime** use Round Time yes · lasts 0.05s
>         - **Projectile (Blast)** pierce 8
>           - **Damage** damage 3
>           - **Lifetime** use Round Time yes · lasts 0.05s
>       - **Bonus damage (Moabs)** +450 damage vs Moabs
>   - **TargetPointer** custom Name Normal
> - **Ability (RocketStormMAD)** cooldown 45s
>   - **Activates attack** lasts 7.5s
>     - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 0.5s
>         - **Emission** spread 90° · count 10 · speed Multiplier Min 1 · speed Multiplier Max 1 · use Main Attack Rotation yes
>         - **Projectile** max pierce 1 · pierce 1
>           - **TravelCurvy** speed 350 · lasts 1.143s · max Turn Angle 45 · turn Rate 720
>             - **Projectile (Blast)** pierce 18
>               - **Damage** damage 5
>               - **Lifetime** use Round Time yes · lasts 0.05s
>               - **Bonus damage (Moabs)** +250 damage vs Moabs
>               - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>             - **Projectile (Blast)** pierce 18
>               - **Damage** damage 5
>               - **Lifetime** use Round Time yes · lasts 0.05s
>               - **Bonus damage (Moabs)** +250 damage vs Moabs
>               - **Bonus damage (Ceramic)** +5 damage vs Ceramic
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Swivel**
**$150** · E $130 · H $160 · I $180
Total $1,000 · XP to unlock 110
*Barrel can swivel much faster.*
%% col-break:68 %%
**Changes** (001)
- no stat change in the model (effect is a crosspath or visual)
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Powerful Darts**
**$1,200** · E $1,020 · H $1,295 · I $1,440
Total $2,200 · XP to unlock 650
*Darts move faster, can pop frozen Bloons and can pop 3 Bloons each.*
%% col-break:68 %%
**Changes** (002)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 3
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Lead
- **Attack › Weapon › Projectile › Travel**: speed 350 → speed 470 · lasts 1.143s → lasts 0.8511s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Buckshot**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $5,200 · XP to unlock 3,000
*Shoots blasts of deadly buckshot instead of darts.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon**: cooldown 0.2s → cooldown 1.2s
- **Attack › Weapon › Emission**: spread 23° → spread 46° · count 1 → count 6 · use Speed Multiplier yes · speed Multiplier Min 1 → speed Multiplier Min 0.9 · speed Multiplier Max 1 → speed Multiplier Max 1.1 · eject Point Randomness 5
- **Attack › Weapon › Projectile**: pierce 3 → pierce 4
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 3
- new **Attack › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
- new **Attack › Weapon › Projectile › Knockback**: lasts 0.2s
- removed **Attack › Weapon › Projectile › Travel**

> [!abstract]- Full stats at 003
> - **Tower** range 20
> - **Attack** camo ✗ · range ∞
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 4
>       - **Damage** damage 3 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bloon Area Denial System**
**$12,000** · E $10,200 · H $12,960 · I $14,400
Total $17,200 · XP to unlock 15,000
*4-barreled auto-cannon that can be set to attack automatically.*
%% col-break:68 %%
**Changes** (004)
- new **Attack (Attack1)**: camo ✗ · range 130
- new **Attack (Attack1) › Weapon**: cooldown 1.2s
- new **Attack (Attack1) › Weapon › Emission**: spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (Attack1) › Weapon › Projectile**: pierce 4
- new **Attack (Attack1) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead
- new **Attack (Attack1) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
- new **Attack (Attack1) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (Attack1) › TargetPointer**: custom Name Normal
- new **Attack (Attack2)**: camo ✗ · range 130
- new **Attack (Attack2) › Weapon**: cooldown 1.2s
- new **Attack (Attack2) › Weapon › Emission**: spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (Attack2) › Weapon › Projectile**: pierce 4
- new **Attack (Attack2) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead
- new **Attack (Attack2) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
- new **Attack (Attack2) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (Attack2) › TargetPointer**: custom Name Normal
- new **Attack (Attack3)**: camo ✗ · range 130
- new **Attack (Attack3) › Weapon**: cooldown 1.2s
- new **Attack (Attack3) › Weapon › Emission**: spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (Attack3) › Weapon › Projectile**: pierce 4
- new **Attack (Attack3) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead
- new **Attack (Attack3) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
- new **Attack (Attack3) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (Attack3) › TargetPointer**: custom Name Normal
- new **Attack (Attack4)**: camo ✗ · range 130
- new **Attack (Attack4) › Weapon**: cooldown 1.2s
- new **Attack (Attack4) › Weapon › Emission**: spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (Attack4) › Weapon › Projectile**: pierce 4
- new **Attack (Attack4) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead
- new **Attack (Attack4) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
- new **Attack (Attack4) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (Attack4) › TargetPointer**: custom Name Normal
- removed **Attack**
- removed **Attack › Weapon**
- removed **Attack › Weapon › Emission**
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › Damage**
- removed **Attack › Weapon › Projectile › TravelStraitSlowdown**
- removed **Attack › Weapon › Projectile › Knockback**
- removed **Attack › TargetPointer**

> [!abstract]- Full stats at 004
> - **Tower** range 20
> - **Attack (Attack1)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 4
>       - **Damage** damage 3 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (Attack2)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 4
>       - **Damage** damage 3 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (Attack3)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 4
>       - **Damage** damage 3 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (Attack4)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 6 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 4
>       - **Damage** damage 3 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 4 · end Pierce 4
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Bloon Exclusion Zone**
**$58,000** · E $49,300 · H $62,640 · I $69,600
Total $75,200 · XP to unlock 55,000
*Upgraded to 6 barrels and massively increased damage. Bloons are excluded from existence.*
%% col-break:68 %%
**Changes** (005)
- new **Attack (AttackBloonExclusionZone1)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone1) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone1) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone1) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone1) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone1) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone1) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone1) › TargetPointer**: custom Name Normal
- new **Attack (AttackBloonExclusionZone2)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone2) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone2) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone2) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone2) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone2) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone2) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone2) › TargetPointer**: custom Name Normal
- new **Attack (AttackBloonExclusionZone3)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone3) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone3) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone3) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone3) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone3) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone3) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone3) › TargetPointer**: custom Name Normal
- new **Attack (AttackBloonExclusionZone4)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone4) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone4) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone4) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone4) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone4) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone4) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone4) › TargetPointer**: custom Name Normal
- new **Attack (AttackBloonExclusionZone5)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone5) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone5) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone5) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone5) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone5) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone5) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone5) › TargetPointer**: custom Name Normal
- new **Attack (AttackBloonExclusionZone6)**: camo ✗ · range 130
- new **Attack (AttackBloonExclusionZone6) › Weapon**: cooldown 1.2s
- new **Attack (AttackBloonExclusionZone6) › Weapon › Emission**: spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
- new **Attack (AttackBloonExclusionZone6) › Weapon › Projectile**: pierce 6
- new **Attack (AttackBloonExclusionZone6) › Weapon › Projectile › Damage**: damage 6 · can't damage Lead
- new **Attack (AttackBloonExclusionZone6) › Weapon › Projectile › TravelStraitSlowdown**: speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
- new **Attack (AttackBloonExclusionZone6) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackBloonExclusionZone6) › TargetPointer**: custom Name Normal
- removed **Attack (Attack1)**
- removed **Attack (Attack1) › Weapon**
- removed **Attack (Attack1) › Weapon › Emission**
- removed **Attack (Attack1) › Weapon › Projectile**
- removed **Attack (Attack1) › Weapon › Projectile › Damage**
- removed **Attack (Attack1) › Weapon › Projectile › TravelStraitSlowdown**
- removed **Attack (Attack1) › Weapon › Projectile › Knockback**
- removed **Attack (Attack1) › TargetPointer**
- removed **Attack (Attack2)**
- removed **Attack (Attack2) › Weapon**
- removed **Attack (Attack2) › Weapon › Emission**
- removed **Attack (Attack2) › Weapon › Projectile**
- removed **Attack (Attack2) › Weapon › Projectile › Damage**
- removed **Attack (Attack2) › Weapon › Projectile › TravelStraitSlowdown**
- removed **Attack (Attack2) › Weapon › Projectile › Knockback**
- removed **Attack (Attack2) › TargetPointer**
- removed **Attack (Attack3)**
- removed **Attack (Attack3) › Weapon**
- removed **Attack (Attack3) › Weapon › Emission**
- removed **Attack (Attack3) › Weapon › Projectile**
- removed **Attack (Attack3) › Weapon › Projectile › Damage**
- removed **Attack (Attack3) › Weapon › Projectile › TravelStraitSlowdown**
- removed **Attack (Attack3) › Weapon › Projectile › Knockback**
- removed **Attack (Attack3) › TargetPointer**
- removed **Attack (Attack4)**
- removed **Attack (Attack4) › Weapon**
- removed **Attack (Attack4) › Weapon › Emission**
- removed **Attack (Attack4) › Weapon › Projectile**
- removed **Attack (Attack4) › Weapon › Projectile › Damage**
- removed **Attack (Attack4) › Weapon › Projectile › TravelStraitSlowdown**
- removed **Attack (Attack4) › Weapon › Projectile › Knockback**
- removed **Attack (Attack4) › TargetPointer**

> [!abstract]- Full stats at 005
> - **Tower** range 20
> - **Attack (AttackBloonExclusionZone1)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (AttackBloonExclusionZone2)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (AttackBloonExclusionZone3)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (AttackBloonExclusionZone4)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (AttackBloonExclusionZone5)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
> - **Attack (AttackBloonExclusionZone6)** camo ✗ · range 130
>   - **Weapon** cooldown 1.2s
>     - **Emission** spread 46° · count 12 · use Speed Multiplier yes · speed Multiplier Min 0.9 · speed Multiplier Max 1.1 · eject Point Randomness 5
>     - **Projectile** pierce 6
>       - **Damage** damage 6 · can't damage Lead
>       - **TravelStraitSlowdown** speed 520 · lasts 0.25s · min Speed 520 · max Distance 130 · starting Pierce 6 · end Pierce 6
>       - **Knockback** lasts 0.2s
>   - **TargetPointer** custom Name Normal
%% col-end %%
