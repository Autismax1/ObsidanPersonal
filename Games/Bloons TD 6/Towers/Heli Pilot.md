---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 1500
cost_hard: 1620
range: 22
damage: 1
pierce: 3
cooldown: 0.57
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Quad Darts
  - Pursuit
  - Razor Rotors
  - Apache Dartship
  - Apache Prime
path_2:
  - Bigger Jets
  - IFR
  - Downdraft
  - Support Chinook
  - Special Poperations
path_3:
  - Faster Darts
  - Faster Firing
  - MOAB Shove
  - Comanche Defense
  - Comanche Commander
paragon: ""
---

# Heli Pilot

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Hovers wherever you direct it. Shoots from twin heavy dart guns.*
> **Cost** **$1,500** · E $1,275 · H $1,620 · I $1,800 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 22 · **Damage** 1 · **Pierce** 3 · **Cooldown** 0.57s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 22
- **Attack** camo ✗ · range 42 · attack Through Walls yes
  - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
    - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
    - **Projectile** pierce 3
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 260 · lasts 1s
    - **AnimateAirUnitOnFire** animation State 1
  - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
  - **HeliMovement** max Speed 40 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 266.7 · movement Force End 133.3 · movement Force End Squared 1.778e+04 · brake Force 177.8 · other Heli Repulson Force 266.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Quad Darts $800 → Pursuit $500 → Razor Rotors $1,450 → Apache Dartship $20,000 → Apache Prime $45,000
  total for 500: $69,250
- **Path 2** Bigger Jets $300 → IFR $600 → Downdraft $3,500 → Support Chinook $9,500 → Special Poperations $30,000
  total for 050: $45,400
- **Path 3** Faster Darts $250 → Faster Firing $350 → MOAB Shove $3,400 → Comanche Defense $8,500 → Comanche Commander $35,000
  total for 005: $49,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Quad Darts**
**$800** · E $680 · H $865 · I $960
Total $2,300 · XP to unlock 200
*Shoots 4 darts per volley instead of 2.*
%% col-break:68 %%
**Changes** (100)
- new **Attack › Weapon (WeaponSecondaryDarts)**: cooldown 0.57s
- new **Attack › Weapon (WeaponSecondaryDarts) › Emission**: projectile Count 2 · spread Projectiles Across Markers yes
- new **Attack › Weapon (WeaponSecondaryDarts) › Projectile**: pierce 3
- new **Attack › Weapon (WeaponSecondaryDarts) › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (WeaponSecondaryDarts) › Projectile › Travel**: speed 260 · lasts 1s
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts)**: cooldown 0.57s
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Emission**: projectile Count 2 · spread Projectiles Across Markers yes
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Projectile**: pierce 3
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Projectile › Travel**: speed 260 · lasts 1s
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › AnimateAirUnitOnFire**: animation State 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Pursuit**
**$500** · E $425 · H $540 · I $600
Total $2,800 · XP to unlock 650
*A new targeting option enables Heli to seek and pursue the Bloons automatically.*
%% col-break:68 %%
**Changes** (200)
- new **Attack › PursuitSetting**: pursuit Distance 32
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Razor Rotors**
**$1,450** · E $1,235 · H $1,565 · I $1,740
Total $4,250 · XP to unlock 2,700
*Razor Rotor blades rip up Bloons on contact, including Lead and Frozen Bloons.*
%% col-break:68 %%
**Changes** (300)
- new **Attack (Rotor Blades_RotorBlades)**: camo ✗ · range 2000 · attack Through Walls yes
- new **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades)**: cooldown 0.45s
- new **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile**: pierce 10
- new **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile › Damage**: damage 2
- new **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile › Lifetime**: lasts 0.1s

> [!abstract]- Full stats at 300
> - **Tower** range 22
> - **Attack** camo ✗ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **Weapon (WeaponSecondaryDarts)** cooldown 0.57s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>       - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
>         - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>         - **Projectile** pierce 3
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 260 · lasts 1s
>         - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
>   - **PursuitSetting** pursuit Distance 32
> - **Attack (Rotor Blades_RotorBlades)** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon (WeaponRotorBlades)** cooldown 0.45s
>     - **Projectile** pierce 10
>       - **Damage** damage 2
>       - **Lifetime** lasts 0.1s
>   - **HeliMovement** max Speed 40 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 266.7 · movement Force End 133.3 · movement Force End Squared 1.778e+04 · brake Force 177.8 · other Heli Repulson Force 266.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Apache Dartship**
**$20,000** · E $17,000 · H $21,600 · I $24,000
Total $24,250 · XP to unlock 20,000
*Adds a large missile array and powerful machine guns.*
%% col-break:68 %%
**Changes** (400)
- **Attack › Weapon (WeaponPrimaryDarts)**: cooldown 0.57s → cooldown 0.4275s
- new **Attack › Weapon (WeaponPrimaryDarts) › SetTriggerOnAirUnitFire**: trigger State 2
- **Attack › Weapon (WeaponSecondaryDarts)**: cooldown 0.57s → cooldown 0.4275s
- **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts)**: cooldown 0.57s → cooldown 0.4275s
- new **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › SetTriggerOnAirUnitFire**: trigger State 2
- new **Attack › Weapon (MachineGun)**: cooldown 0.05s
- new **Attack › Weapon (MachineGun) › Emission**: spread 8° · count 1
- new **Attack › Weapon (MachineGun) › Projectile**: pierce 7
- new **Attack › Weapon (MachineGun) › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon (MachineGun) › Projectile › Travel**: speed 375 · lasts 0.224s
- new **Attack › Weapon (MachineGun) › SetTriggerOnAirUnitFire**: trigger State 3
- **Attack › PursuitSetting**: pursuit Distance 32 → pursuit Distance 40
- new **Attack (Missiles_MissileArrayFirst)**: camo ✗ · range 84 · attack Through Walls yes
- new **Attack (Missiles_MissileArrayFirst) › Weapon**: cooldown 1s
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Emission**: projectile Count 4 · spread Projectiles Across Markers yes
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › Travel**: speed 135 · lasts 1.548s
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › Seeking**: distance 375 · track New Targets yes · max Seek Angle 90 · turn Rate 250
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Attack (Missiles_MissileArrayFirst) › Weapon › AnimateAirUnitOnFire**: animation State 1
- **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile**: pierce 10 → pierce 20
- **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile › Damage**: damage 2 → damage 4
- **AirUnit › HeliMovement**: max Speed 40 → max Speed 50 · movement Force Start 266.7 → movement Force Start 333.3 · movement Force End 133.3 → movement Force End 166.7 · movement Force End Squared 1.778e+04 → movement Force End Squared 2.778e+04 · brake Force 177.8 → brake Force 222.2 · other Heli Repulson Force 266.7 → other Heli Repulson Force 333.3
- removed **Attack › Weapon (WeaponPrimaryDarts) › AnimateAirUnitOnFire**
- removed **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › AnimateAirUnitOnFire**

> [!abstract]- Full stats at 400
> - **Tower** range 22
> - **Attack** camo ✗ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.4275s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>     - **SetTriggerOnAirUnitFire** trigger State 2
>   - **Weapon (WeaponSecondaryDarts)** cooldown 0.4275s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>       - **Weapon (WeaponPrimaryDarts)** cooldown 0.4275s
>         - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>         - **Projectile** pierce 3
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 260 · lasts 1s
>         - **SetTriggerOnAirUnitFire** trigger State 2
>   - **Weapon (MachineGun)** cooldown 0.05s
>     - **Emission** spread 8° · count 1
>     - **Projectile** pierce 7
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 375 · lasts 0.224s
>     - **SetTriggerOnAirUnitFire** trigger State 3
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
>   - **PursuitSetting** pursuit Distance 40
> - **Attack (Missiles_MissileArrayFirst)** camo ✗ · range 84 · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Emission** projectile Count 4 · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 135 · lasts 1.548s
>       - **Seeking** distance 375 · track New Targets yes · max Seek Angle 90 · turn Rate 250
>         - **Projectile (Explosion)** pierce 40
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** lasts 0.1s
>     - **AnimateAirUnitOnFire** animation State 1
> - **Attack (Rotor Blades_RotorBlades)** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon (WeaponRotorBlades)** cooldown 0.45s
>     - **Projectile** pierce 20
>       - **Damage** damage 4
>       - **Lifetime** lasts 0.1s
>   - **HeliMovement** max Speed 50 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 333.3 · movement Force End 166.7 · movement Force End Squared 2.778e+04 · brake Force 222.2 · other Heli Repulson Force 333.3 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Apache Prime**
**$45,000** · E $38,250 · H $48,600 · I $54,000
Total $69,250 · XP to unlock 55,000
*The Apache Prime leaves most Bloons wishing they'd never been inflated.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile**: pierce 3 → pierce 23
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 1 → damage 6 · can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack › Weapon (WeaponSecondaryDarts) › Projectile**: pierce 3 → pierce 23
- **Attack › Weapon (WeaponSecondaryDarts) › Projectile › Damage**: damage 1 → damage 6 · can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Projectile**: pierce 3 → pierce 23
- **Attack › Weapon (WeaponSecondaryDarts) › ResetRateOnInitialise › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 1 → damage 6 · can't damage Lead, Frozen → can't damage Lead, Purple
- **Attack › Weapon (MachineGun) › Projectile**: pierce 7 → pierce 11
- **Attack › Weapon (MachineGun) › Projectile › Damage**: damage 1 → damage 5 · can't damage Lead, Frozen → can't damage Purple
- new **Attack (Missiles_MissileArrayFirst) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +15 damage vs Moabs
- **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile**: pierce 20 → pierce 40
- **Attack (Rotor Blades_RotorBlades) › Weapon (WeaponRotorBlades) › Projectile › Damage**: damage 4 → damage 8

> [!abstract]- Full stats at 500
> - **Tower** range 22
> - **Attack** camo ✗ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.4275s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 23
>       - **Damage** damage 6 · can't damage Lead, Purple
>       - **Travel** speed 260 · lasts 1s
>     - **SetTriggerOnAirUnitFire** trigger State 2
>   - **Weapon (WeaponSecondaryDarts)** cooldown 0.4275s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 23
>       - **Damage** damage 6 · can't damage Lead, Purple
>       - **Travel** speed 260 · lasts 1s
>       - **Weapon (WeaponPrimaryDarts)** cooldown 0.4275s
>         - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>         - **Projectile** pierce 23
>           - **Damage** damage 6 · can't damage Lead, Purple
>           - **Travel** speed 260 · lasts 1s
>         - **SetTriggerOnAirUnitFire** trigger State 2
>   - **Weapon (MachineGun)** cooldown 0.05s
>     - **Emission** spread 8° · count 1
>     - **Projectile** pierce 11
>       - **Damage** damage 5 · can't damage Purple
>       - **Travel** speed 375 · lasts 0.224s
>     - **SetTriggerOnAirUnitFire** trigger State 3
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
>   - **PursuitSetting** pursuit Distance 40
> - **Attack (Missiles_MissileArrayFirst)** camo ✗ · range 84 · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Emission** projectile Count 4 · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 135 · lasts 1.548s
>       - **Seeking** distance 375 · track New Targets yes · max Seek Angle 90 · turn Rate 250
>         - **Projectile (Explosion)** pierce 40
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Bonus damage (Moabs)** +15 damage vs Moabs
>     - **AnimateAirUnitOnFire** animation State 1
> - **Attack (Rotor Blades_RotorBlades)** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon (WeaponRotorBlades)** cooldown 0.45s
>     - **Projectile** pierce 40
>       - **Damage** damage 8
>       - **Lifetime** lasts 0.1s
>   - **HeliMovement** max Speed 50 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 333.3 · movement Force End 166.7 · movement Force End Squared 2.778e+04 · brake Force 222.2 · other Heli Repulson Force 333.3 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Jets**
**$300** · E $255 · H $325 · I $360
Total $1,800 · XP to unlock 150
*Powerful jets make Heli move much faster.*
%% col-break:68 %%
**Changes** (010)
- **AirUnit › HeliMovement**: max Speed 40 → max Speed 70 · movement Force Start 266.7 → movement Force Start 466.7 · movement Force End 133.3 → movement Force End 233.3 · movement Force End Squared 1.778e+04 → movement Force End Squared 5.444e+04 · brake Force 177.8 → brake Force 311.1 · other Heli Repulson Force 266.7 → other Heli Repulson Force 466.7
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · IFR**
**$600** · E $510 · H $650 · I $720
Total $2,400 · XP to unlock 650
*Allows Heli Pilot to detect and shoot Camo Bloons.*
%% col-break:68 %%
**Changes** (020)
- **Attack**: camo ✗ → camo ✓
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Downdraft**
**$3,500** · E $2,975 · H $3,780 · I $4,200
Total $5,900 · XP to unlock 3,300
*Blows Bloons away from the Heli, back toward the entrance.*
%% col-break:68 %%
**Changes** (030)
- new **Attack (Downdraft_Downdraft)**: camo ✓ · range 2000 · attack Through Walls yes
- new **Attack (Downdraft_Downdraft) › Weapon**: cooldown 0.18s
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft)**: pierce 2
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › FilterMutatedTarget**: mutation Ids Wind
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › FilterOutTag (ProjectileDowndraft)**: tag Moabs
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › FilterOutTag (ProjectileDowndraft) #2**: tag Lead · disable When Support Mutator IDs false
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Lifetime**: lasts 0.1s
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Filter › FilterMutatedTarget**: mutation Ids Wind
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Filter › FilterOutTag (ProjectileDowndraft)**: tag Moabs
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Filter › FilterOutTag (ProjectileDowndraft) #2**: tag Lead · disable When Support Mutator IDs false
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Wind**: distance Min 32 · distance Max 150 · chance 1 · speed Multiplier 1
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › CollideExtraPierceReduction**: bloon Tag Ceramic · extra Amount 1

> [!abstract]- Full stats at 030
> - **Tower** range 22
> - **Attack** camo ✓ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **Attack (Downdraft_Downdraft)** camo ✓ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 0.18s
>     - **Projectile (ProjectileDowndraft)** pierce 2
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>       - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Lifetime** lasts 0.1s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>         - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Wind** distance Min 32 · distance Max 150 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>   - **HeliMovement** max Speed 70 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 466.7 · movement Force End 233.3 · movement Force End Squared 5.444e+04 · brake Force 311.1 · other Heli Repulson Force 466.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Support Chinook**
**$9,500** · E $8,075 · H $10,260 · I $11,400
Total $15,400 · XP to unlock 15,000
*Blows back many more Bloons and gains abilities: Drops lives and cash crates, and can pick up and redeploy most Monkey types.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 1 → damage 2
- **Attack (Downdraft_Downdraft) › Weapon**: cooldown 0.18s → cooldown 0.15s
- **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft)**: pierce 2 → pierce 4
- **Attack (Downdraft_Downdraft) › Weapon › Projectile (ProjectileDowndraft) › Wind**: distance Min 32 → distance Min 64
- **AirUnit › HeliMovement**: max Speed 70 → max Speed 80 · movement Force Start 466.7 → movement Force Start 533.3 · movement Force End 233.3 → movement Force End 266.7 · movement Force End Squared 5.444e+04 → movement Force End Squared 7.111e+04 · brake Force 311.1 → brake Force 355.6 · other Heli Repulson Force 466.7 → other Heli Repulson Force 533.3
- new **Ability (Redeploy)**: cooldown 45s
- new **Ability (Redeploy) › Redeploy**: helper Message Invalid Locs Key Heli Pilot Redeploy Message Banned
- new **Ability (Support Drop)**: cooldown 90s
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash)**: camo ✓ · range 42 · attack Through Walls yes
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon**: fire Between Rounds yes · cooldown 99999s
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile**: pierce ∞
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › Lifetime**: rounds ∞ · lasts 0.3889s
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › Travel**: speed 90 · lasts 0.3889s
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › On expire › Projectile (Collectable)**: pierce ∞
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › On expire › Projectile (Collectable) › Pickup**: collect Radius 50
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › On expire › Projectile (Collectable) › Cash**: min $1550 · max $1550 · emitted By Cash Earned Multiplier 1
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › On expire › Projectile (Collectable) › Lifetime**: rounds ∞ · lasts 15s
- new **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › AngleToMapCenter**: offset 22.5
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives)**: camo ✓ · range 42 · attack Through Walls yes
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon**: fire Between Rounds yes · cooldown 99999s
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile**: pierce ∞
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › Lifetime**: rounds ∞ · lasts 0.3889s
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › Travel**: speed 90 · lasts 0.3889s
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › On expire › Projectile (Collectable)**: pierce ∞
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › On expire › Projectile (Collectable) › Pickup**: collect Radius 50
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › On expire › Projectile (Collectable) › Lives**: min $10 · max $10
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › On expire › Projectile (Collectable) › Lifetime**: rounds ∞ · lasts 15s
- new **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › AngleToMapCenter**: offset -22.5
- new **Ability (Support Drop) › ActivateAbilitiesOnAbility**: ability To Find Support Drop

> [!abstract]- Full stats at 040
> - **Tower** range 22
> - **Attack** camo ✓ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **Attack (Downdraft_Downdraft)** camo ✓ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 0.15s
>     - **Projectile (ProjectileDowndraft)** pierce 4
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>       - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Lifetime** lasts 0.1s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>         - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Wind** distance Min 64 · distance Max 150 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>   - **HeliMovement** max Speed 80 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 533.3 · movement Force End 266.7 · movement Force End Squared 7.111e+04 · brake Force 355.6 · other Heli Repulson Force 533.3 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
> - **Ability (Redeploy)** cooldown 45s
>   - **Redeploy** helper Message Invalid Locs Key Heli Pilot Redeploy Message Banned
> - **Ability (Support Drop)** cooldown 90s
>     - **Attack (AttackCash)** camo ✓ · range 42 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Lifetime** rounds ∞ · lasts 0.3889s
>           - **Travel** speed 90 · lasts 0.3889s
>             - **Projectile (Collectable)** pierce ∞
>               - **Pickup** collect Radius 50
>               - **Cash** min $1550 · max $1550 · emitted By Cash Earned Multiplier 1
>               - **Lifetime** rounds ∞ · lasts 15s
>         - **AngleToMapCenter** offset 22.5
>     - **Attack (AttackLives)** camo ✓ · range 42 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Lifetime** rounds ∞ · lasts 0.3889s
>           - **Travel** speed 90 · lasts 0.3889s
>             - **Projectile (Collectable)** pierce ∞
>               - **Pickup** collect Radius 50
>               - **Lives** min $10 · max $10
>               - **Lifetime** rounds ∞ · lasts 15s
>         - **AngleToMapCenter** offset -22.5
>   - **ActivateAbilitiesOnAbility** ability To Find Support Drop
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Special Poperations**
**$30,000** · E $25,500 · H $32,400 · I $36,000
Total $45,400 · XP to unlock 40,000
*Deploys a powerful special Monkey Marine with a machine gun.*
%% col-break:68 %%
**Changes** (050)
- **Attack (Downdraft_Downdraft) › Weapon**: cooldown 0.15s → cooldown 0.075s
- **AirUnit › HeliMovement**: max Speed 80 → max Speed 100 · movement Force Start 533.3 → movement Force Start 666.7 · movement Force End 266.7 → movement Force End 333.3 · movement Force End Squared 7.111e+04 → movement Force End Squared 1.111e+05 · brake Force 355.6 → brake Force 444.4 · other Heli Repulson Force 533.3 → other Heli Repulson Force 666.7
- **Ability (Redeploy)**: cooldown 45s → cooldown 15s
- **Ability (Support Drop) › Activates attack › Attack (AttackCash) › Weapon › Projectile › On expire › Projectile (Collectable) › Cash**: min $1550 → min $4500 · max $1550 → max $4500
- **Ability (Support Drop) › Activates attack › Attack (AttackLives) › Weapon › Projectile › On expire › Projectile (Collectable) › Lives**: min $10 → min $25 · max $10 → max $25
- new **Ability (Special Poperations)**: cooldown 25s
- new **Ability (Special Poperations) › FindDeploymentLocation**: search Radius 50 · point Distance 5
- new **Ability (Special Poperations) › FindDeploymentLocation › Tower (Marine)**: tower Marine
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner) › Weapon**: fire Between Rounds yes · cooldown 99999s
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner) › Weapon › Projectile**: max pierce ∞ · pierce 1
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner) › Weapon › Projectile › CreateTower**: position At Target yes
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner) › Weapon › Projectile › CreateTower › Tower (Marine)**: tower Marine
- new **Ability (Special Poperations) › Activates attack › Attack (Spawner) › Weapon › Projectile › Lifetime**: rounds 1 · lasts 0.05s

> [!abstract]- Full stats at 050
> - **Tower** range 22
> - **Attack** camo ✓ · range 42 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.57s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Travel** speed 260 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **Attack (Downdraft_Downdraft)** camo ✓ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 0.075s
>     - **Projectile (ProjectileDowndraft)** pierce 4
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>       - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Lifetime** lasts 0.1s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (ProjectileDowndraft)** tag Moabs
>         - **FilterOutTag (ProjectileDowndraft) #2** tag Lead · disable When Support Mutator IDs false
>       - **Wind** distance Min 64 · distance Max 150 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>   - **HeliMovement** max Speed 100 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 666.7 · movement Force End 333.3 · movement Force End Squared 1.111e+05 · brake Force 444.4 · other Heli Repulson Force 666.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
> - **Ability (Redeploy)** cooldown 15s
>   - **Redeploy** helper Message Invalid Locs Key Heli Pilot Redeploy Message Banned
> - **Ability (Support Drop)** cooldown 90s
>     - **Attack (AttackCash)** camo ✓ · range 42 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Lifetime** rounds ∞ · lasts 0.3889s
>           - **Travel** speed 90 · lasts 0.3889s
>             - **Projectile (Collectable)** pierce ∞
>               - **Pickup** collect Radius 50
>               - **Cash** min $4500 · max $4500 · emitted By Cash Earned Multiplier 1
>               - **Lifetime** rounds ∞ · lasts 15s
>         - **AngleToMapCenter** offset 22.5
>     - **Attack (AttackLives)** camo ✓ · range 42 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Lifetime** rounds ∞ · lasts 0.3889s
>           - **Travel** speed 90 · lasts 0.3889s
>             - **Projectile (Collectable)** pierce ∞
>               - **Pickup** collect Radius 50
>               - **Lives** min $25 · max $25
>               - **Lifetime** rounds ∞ · lasts 15s
>         - **AngleToMapCenter** offset -22.5
>   - **ActivateAbilitiesOnAbility** ability To Find Support Drop
> - **Ability (Special Poperations)** cooldown 25s
>   - **FindDeploymentLocation** search Radius 50 · point Distance 5
>     - **Tower (Marine)** tower Marine
>     - **Attack (Spawner)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** max pierce ∞ · pierce 1
>           - **CreateTower** position At Target yes
>             - **Tower (Marine)** tower Marine
>           - **Lifetime** rounds 1 · lasts 0.05s
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Darts**
**$250** · E $215 · H $270 · I $300
Total $1,750 · XP to unlock 140
*Darts are propelled much faster through the air.*
%% col-break:68 %%
**Changes** (001)
- **Attack**: range 42 → range 54.6
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile › Travel**: speed 260 → speed 416
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Faster Firing**
**$350** · E $300 · H $380 · I $420
Total $2,100 · XP to unlock 550
*Faster attack speed for all Heli attacks.*
%% col-break:68 %%
**Changes** (002)
- **Attack › Weapon (WeaponPrimaryDarts)**: cooldown 0.57s → cooldown 0.456s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · MOAB Shove**
**$3,400** · E $2,890 · H $3,670 · I $4,080
Total $5,500 · XP to unlock 2,500
*Can collide with and shove MOAB-class Bloons, reversing or slowing their movement. Shove is amplified by Bigger Jets and IFR upgrades.*
%% col-break:68 %%
**Changes** (003)
- new **AttackAirUnit**: camo ✗ · range 2000 · attack Through Walls yes
- new **AttackAirUnit › Weapon**: cooldown 3s
- new **AttackAirUnit › Weapon › Projectile**: max pierce 1 · pierce 1
- new **AttackAirUnit › Weapon › Projectile › Travel**: speed 270 · lasts 7.407s
- new **AttackAirUnit › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 10
- new **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs
- new **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
- new **MoabShoveZone**: range 42 · moab Push Speed Scale Cap -0.3 · bfb Push Speed Scale Cap 0.16 · zomg Push Speed Scale Cap 0.75
- new **MoabShoveZone › FilterOutTag**: tag Zomg

> [!abstract]- Full stats at 003
> - **Tower** range 22
> - **Attack** camo ✗ · range 54.6 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.456s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 416 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **AttackAirUnit** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 3s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 7.407s
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>         - **Projectile (Explosion)** pierce 10
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Bonus damage (Moabs)** +5 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
> - **MoabShoveZone** range 42 · moab Push Speed Scale Cap -0.3 · bfb Push Speed Scale Cap 0.16 · zomg Push Speed Scale Cap 0.75
>   - **FilterOutTag** tag Zomg
>   - **HeliMovement** max Speed 40 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 266.7 · movement Force End 133.3 · movement Force End Squared 1.778e+04 · brake Force 177.8 · other Heli Repulson Force 266.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Comanche Defense**
**$8,500** · E $7,225 · H $9,180 · I $10,200
Total $14,000 · XP to unlock 12,500
*Automatically calls in mini Comanches when they're most needed.*
%% col-break:68 %%
**Changes** (004)
- new **ComancheDefence**: reinforcement Count 3 · duration Frames 900
- new **ComancheDefence › Tower (ComancheDefenceHeli)**: tower ComancheDefenceHeli
- new **SyncTargetPriorityWithSubTowers**: target Type Must Exist yes
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 1 → damage 2
- **AttackAirUnit › Weapon**: cooldown 3s → cooldown 1s
- **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 10 → pierce 30
- **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 → damage 3
- **MoabShoveZone**: moab Push Speed Scale Cap -0.3 → moab Push Speed Scale Cap -0.4 · zomg Push Speed Scale Cap 0.75 → zomg Push Speed Scale Cap 0.2 · ~~bfb Push Speed Scale Cap 0.16~~
- removed **MoabShoveZone › FilterOutTag**

> [!abstract]- Full stats at 004
> - **Tower** range 22
> - **ComancheDefence** reinforcement Count 3 · duration Frames 900
>   - **Tower (ComancheDefenceHeli)** tower ComancheDefenceHeli
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · range 54.6 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.456s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Travel** speed 416 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **AttackAirUnit** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 7.407s
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>         - **Projectile (Explosion)** pierce 30
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Bonus damage (Moabs)** +5 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
> - **MoabShoveZone** range 42 · moab Push Speed Scale Cap -0.4 · zomg Push Speed Scale Cap 0.2
>   - **HeliMovement** max Speed 40 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 266.7 · movement Force End 133.3 · movement Force End Squared 1.778e+04 · brake Force 177.8 · other Heli Repulson Force 266.7 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Comanche Commander**
**$35,000** · E $29,750 · H $37,800 · I $42,000
Total $49,000 · XP to unlock 50,000
*Upgraded weapons. Also automatically calls in 3 more Comanches. Permanently.*
%% col-break:68 %%
**Changes** (005)
- **ComancheDefence**: duration Frames 900 → duration Frames ∞ · immediate yes
- **Attack › Weapon (WeaponPrimaryDarts) › Projectile › Damage**: damage 2 → damage 3
- **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 3 → damage 15
- **AttackAirUnit › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +5 damage vs Moabs → +8 damage vs Moabs
- **AirUnit › HeliMovement**: max Speed 40 → max Speed 50 · movement Force Start 266.7 → movement Force Start 333.3 · movement Force End 133.3 → movement Force End 166.7 · movement Force End Squared 1.778e+04 → movement Force End Squared 2.778e+04 · brake Force 177.8 → brake Force 222.2 · other Heli Repulson Force 266.7 → other Heli Repulson Force 333.3

> [!abstract]- Full stats at 005
> - **Tower** range 22
> - **ComancheDefence** reinforcement Count 3 · duration Frames ∞ · immediate yes
>   - **Tower (ComancheDefenceHeli)** tower ComancheDefenceHeli
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · range 54.6 · attack Through Walls yes
>   - **Weapon (WeaponPrimaryDarts)** cooldown 0.456s
>     - **Emission** projectile Count 2 · spread Projectiles Across Markers yes
>     - **Projectile** pierce 3
>       - **Damage** damage 3 · can't damage Lead, Frozen
>       - **Travel** speed 416 · lasts 1s
>     - **AnimateAirUnitOnFire** animation State 1
>   - **PatrolPointsSetting** point Switch Distance 5 · point Switch Distance Squared 25 · dot Spacing 12 · dot Offset 18 · line Delay 0.2
> - **AttackAirUnit** camo ✗ · range 2000 · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 7.407s
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>         - **Projectile (Explosion)** pierce 30
>           - **Damage** damage 15 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Bonus damage (Moabs)** +8 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
> - **MoabShoveZone** range 42 · moab Push Speed Scale Cap -0.4 · zomg Push Speed Scale Cap 0.2
>   - **HeliMovement** max Speed 50 · rotation Speed 0.08 · strafe Distance 60 · strafe Distance Squared 3600 · other Heli Repulsion Range 30 · other Heli Repulsion Range Squared 900 · movement Force Start 333.3 · movement Force End 166.7 · movement Force End Squared 2.778e+04 · brake Force 222.2 · other Heli Repulson Force 333.3 · slowdown Radius Max 15 · slowdown Radius Max Squared 225 · slowdown Radius Min 0.01 · slowdown Radius Min Squared 0.0001 · min Velocity Cap Scale 0.01 · tilt Angle 25 · patrol Pursuit Radius 40
%% col-end %%
