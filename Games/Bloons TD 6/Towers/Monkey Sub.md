---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 325
cost_hard: 350
range: 42
damage: 1
pierce: 2
cooldown: 0.75
camo: true
cant_damage:
  - Lead
  - Frozen
path_1:
  - Longer Range
  - Advanced Intel
  - Submerge and Support
  - Bloontonium Reactor
  - Energizer
path_2:
  - Barbed Darts
  - Heat-tipped Darts
  - Ballistic Missile
  - First Strike Capability
  - Pre-emptive Strike
path_3:
  - Twin Guns
  - Airburst Darts
  - Triple Guns
  - Armor Piercing Darts
  - Sub Commander
paragon: "Nautic Siege Core"
---

# Monkey Sub

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Shoots homing torp-e-darts at nearby Bloons. Must be placed in water.*
> **Cost** **$325** · E $275 · H $350 · I $390 ([[Costs and XP|difficulty prices]])
> **Placed on** water · **Range** 42 · **Damage** 1 · **Pierce** 2 · **Cooldown** 0.75s · **Camo** ✓ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 42
- **Attack** camo ✓
  - **Weapon** cooldown 0.75s
    - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
    - **Projectile** pierce 2
      - **Travel** speed 170 · lasts 1.5s
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
    - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Longer Range $130 → Advanced Intel $500 → Submerge and Support $700 → Bloontonium Reactor $2,400 → Energizer $28,000
  total for 500: $32,055
- **Path 2** Barbed Darts $450 → Heat-tipped Darts $300 → Ballistic Missile $1,350 → First Strike Capability $13,000 → Pre-emptive Strike $29,000
  total for 050: $44,425
- **Path 3** Twin Guns $450 → Airburst Darts $1,000 → Triple Guns $1,100 → Armor Piercing Darts $2,500 → Sub Commander $25,000
  total for 005: $30,375
- **Paragon** [[#Paragon|Nautic Siege Core]] $400,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Longer Range**
**$130** · E $110 · H $140 · I $155
Total $455 · XP to unlock 125
*Increases attack range.*
%% col-break:68 %%
**Changes** (100)
- **Tower**: range 42 → range 52
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Advanced Intel**
**$500** · E $425 · H $540 · I $600
Total $955 · XP to unlock 750
*Allows long range targeting of Bloons in radius of your other towers.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon › Projectile › Travel**: lasts 1.5s → lasts 2.941s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Submerge and Support**
**$700** · E $595 · H $755 · I $840
Total $1,655 · XP to unlock 2,250
*Adds Submerge targeting option that permanently reveals Camo Bloons in its radius but does not attack while submerged.*
%% col-break:68 %%
**Changes** (300)
- new **Submerge**: ability Cooldown Speed Scale 1 · ability Cooldown Speed Scale Global 1 · submerge Depth 14.2 · submerge Speed 20 · hero Xp Scale 1
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack)**: camo ✓ · range 2000
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon**: cooldown 1.35s
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse)**: pierce 100
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse) › RemoveBloonModifiers**: cleanse Camo yes
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › WeaponRateMin**: min 1.35
- new **LinkProjectileRadiusToTowerRange**: base Tower Range 52 · display Radius 50
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse)**: pierce 100
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › RemoveBloonModifiers**: cleanse Camo yes
- new **Attack (SubmergedAttack_SubmergeAttack)**: camo ✓ · range 2000
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon**: cooldown 1.35s
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse)**: pierce 100
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse) › RemoveBloonModifiers**: cleanse Camo yes
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon › WeaponRateMin**: min 1.35

> [!abstract]- Full stats at 300
> - **Tower** range 52
> - **Submerge** ability Cooldown Speed Scale 1 · ability Cooldown Speed Scale Global 1 · submerge Depth 14.2 · submerge Speed 20 · hero Xp Scale 1
>   - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>     - **Weapon** cooldown 1.35s
>       - **Projectile (Pulse)** pierce 100
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **RemoveBloonModifiers** cleanse Camo yes
>       - **WeaponRateMin** min 1.35
> - **LinkProjectileRadiusToTowerRange** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 100
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **RemoveBloonModifiers** cleanse Camo yes
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 2
>       - **Travel** speed 170 · lasts 2.941s
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>   - **Weapon** cooldown 1.35s
>     - **Projectile (Pulse)** pierce 100
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **RemoveBloonModifiers** cleanse Camo yes
>     - **WeaponRateMin** min 1.35
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bloontonium Reactor**
**$2,400** · E $2,040 · H $2,590 · I $2,880
Total $4,055 · XP to unlock 11,000
*Submerge to detect Camo, pop Bloons and reduce ability cooldowns of nearby water-based Monkeys by 15%.*
%% col-break:68 %%
**Changes** (400)
- **Submerge**: ability Cooldown Speed Scale 1 → ability Cooldown Speed Scale 1.15 · submerge Depth 14.2 → submerge Depth 13.8 · support Mutator Priority 1
- **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon**: cooldown 1.35s → cooldown 0.28s
- **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › WeaponRateMin**: min 1.35 → min 0.28
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage)**: cooldown 0.28s
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse)**: pierce 50
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › FilterOutTag**: tag ReactorDamage
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Damage**: damage 1 · can't damage Lead
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Filter › FilterOutTag**: tag ReactorDamage
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › AddTagToBloon**: bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › WeaponRateMin**: min 0.28
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400)**: base Tower Range 52 · display Radius 50
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse)**: pierce 100
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse) › RemoveBloonModifiers**: cleanse Camo yes
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2**: base Tower Range 52 · display Radius 50
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse)**: pierce 50
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › FilterOutTag**: tag ReactorDamage
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Damage**: damage 1 · can't damage Lead
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Filter › FilterOutTag**: tag ReactorDamage
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › AddTagToBloon**: bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2
- **Attack (SubmergedAttack_SubmergeAttack) › Weapon**: cooldown 1.35s → cooldown 0.28s
- **Attack (SubmergedAttack_SubmergeAttack) › Weapon › WeaponRateMin**: min 1.35 → min 0.28
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage)**: cooldown 0.28s
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse)**: pierce 50
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › FilterOutTag**: tag ReactorDamage
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Damage**: damage 1 · can't damage Lead
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Filter › FilterOutTag**: tag ReactorDamage
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › AddTagToBloon**: bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › WeaponRateMin**: min 0.28
- removed **LinkProjectileRadiusToTowerRange**
- removed **LinkProjectileRadiusToTowerRange › Projectile (Pulse)**
- removed **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Lifetime**
- removed **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › RemoveBloonModifiers**

> [!abstract]- Full stats at 400
> - **Tower** range 52
> - **Submerge** ability Cooldown Speed Scale 1.15 · ability Cooldown Speed Scale Global 1 · submerge Depth 13.8 · submerge Speed 20 · hero Xp Scale 1 · support Mutator Priority 1
>   - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>     - **Weapon** cooldown 0.28s
>       - **Projectile (Pulse)** pierce 100
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **RemoveBloonModifiers** cleanse Camo yes
>       - **WeaponRateMin** min 0.28
>     - **Weapon (WeaponDamage)** cooldown 0.28s
>       - **Projectile (Pulse)** pierce 50
>         - **FilterOutTag** tag ReactorDamage
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **Damage** damage 1 · can't damage Lead
>           - **FilterOutTag** tag ReactorDamage
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>         - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
>       - **WeaponRateMin** min 0.28
> - **LinkProjectileRadiusToTowerRange (MonkeySub-400)** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 100
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **RemoveBloonModifiers** cleanse Camo yes
> - **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 50
>     - **FilterOutTag** tag ReactorDamage
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **Damage** damage 1 · can't damage Lead
>       - **FilterOutTag** tag ReactorDamage
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 2
>       - **Travel** speed 170 · lasts 2.941s
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>   - **Weapon** cooldown 0.28s
>     - **Projectile (Pulse)** pierce 100
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **RemoveBloonModifiers** cleanse Camo yes
>     - **WeaponRateMin** min 0.28
>   - **Weapon (WeaponDamage)** cooldown 0.28s
>     - **Projectile (Pulse)** pierce 50
>       - **FilterOutTag** tag ReactorDamage
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **Damage** damage 1 · can't damage Lead
>         - **FilterOutTag** tag ReactorDamage
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
>     - **WeaponRateMin** min 0.28
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Energizer**
**$28,000** · E $23,800 · H $30,240 · I $33,600
Total $32,055 · XP to unlock 33,000
*Reduces ability cooldowns everywhere by 20% and by 40% for Water based Monkeys. While in radius, Heroes earn XP 50% faster.*
%% col-break:68 %%
**Changes** (500)
- **Submerge**: ability Cooldown Speed Scale 1.15 → ability Cooldown Speed Scale 1.2 · ability Cooldown Speed Scale Global 1 → ability Cooldown Speed Scale Global 1.2 · hero Xp Scale 1 → hero Xp Scale 1.5 · support Mutator Priority 1 → support Mutator Priority 2
- **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse)**: pierce 100 → pierce 1000
- **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse)**: pierce 50 → pierce 1000
- **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Damage**: damage 1 → damage 5
- new **Submerge › Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500)**: base Tower Range 52 · display Radius 50
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) › Projectile (Pulse)**: pierce 1000
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) › Projectile (Pulse) › RemoveBloonModifiers**: cleanse Camo yes
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2**: base Tower Range 52 · display Radius 50
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse)**: pierce 1000
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › FilterOutTag**: tag ReactorDamage
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › Lifetime**: rounds 1 · lasts 0.1s
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › Damage**: damage 5 · can't damage Lead
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › Filter › FilterOutTag**: tag ReactorDamage
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2 › Projectile (Pulse) › AddTagToBloon**: bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 5
- **Attack (SubmergedAttack_SubmergeAttack) › Weapon › Projectile (Pulse)**: pierce 100 → pierce 1000
- **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse)**: pierce 50 → pierce 1000
- **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Damage**: damage 1 → damage 5
- new **Attack (SubmergedAttack_SubmergeAttack) › Weapon (WeaponDamage) › Projectile (Pulse) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400)**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse)**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse) › Lifetime**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) › Projectile (Pulse) › RemoveBloonModifiers**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse)**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › FilterBloonIfDamageType**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Lifetime**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Damage**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Filter › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › Filter › FilterBloonIfDamageType**
- removed **LinkProjectileRadiusToTowerRange (MonkeySub-400) #2 › Projectile (Pulse) › AddTagToBloon**

> [!abstract]- Full stats at 500
> - **Tower** range 52
> - **Submerge** ability Cooldown Speed Scale 1.2 · ability Cooldown Speed Scale Global 1.2 · submerge Depth 13.8 · submerge Speed 20 · hero Xp Scale 1.5 · support Mutator Priority 2
>   - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>     - **Weapon** cooldown 0.28s
>       - **Projectile (Pulse)** pierce 1000
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **RemoveBloonModifiers** cleanse Camo yes
>       - **WeaponRateMin** min 0.28
>     - **Weapon (WeaponDamage)** cooldown 0.28s
>       - **Projectile (Pulse)** pierce 1000
>         - **FilterOutTag** tag ReactorDamage
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **Damage** damage 5 · can't damage Lead
>         - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>           - **FilterOutTag** tag ReactorDamage
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>         - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
>       - **WeaponRateMin** min 0.28
> - **LinkProjectileRadiusToTowerRange (MonkeySub-500)** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 1000
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **RemoveBloonModifiers** cleanse Camo yes
> - **LinkProjectileRadiusToTowerRange (MonkeySub-500) #2** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 1000
>     - **FilterOutTag** tag ReactorDamage
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **Damage** damage 5 · can't damage Lead
>     - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>       - **FilterOutTag** tag ReactorDamage
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 2
>       - **Travel** speed 170 · lasts 2.941s
>       - **Damage** damage 5 · can't damage Lead, Frozen
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>   - **Weapon** cooldown 0.28s
>     - **Projectile (Pulse)** pierce 1000
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **RemoveBloonModifiers** cleanse Camo yes
>     - **WeaponRateMin** min 0.28
>   - **Weapon (WeaponDamage)** cooldown 0.28s
>     - **Projectile (Pulse)** pierce 1000
>       - **FilterOutTag** tag ReactorDamage
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **Damage** damage 5 · can't damage Lead
>       - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>         - **FilterOutTag** tag ReactorDamage
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **AddTagToBloon** bloon Tag ReactorDamage · layers ∞ · lasts 0.28s
>     - **WeaponRateMin** min 0.28
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Barbed Darts**
**$450** · E $385 · H $485 · I $540
Total $775 · XP to unlock 130
*Sub's darts can pop an additional 3 Bloons. Enhances pierce of other weapons.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon › Projectile**: pierce 2 → pierce 5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Heat-tipped Darts**
**$300** · E $255 · H $325 · I $360
Total $1,075 · XP to unlock 600
*Heat tipped darts allow the Monkey Sub to pop Frozen and Lead Bloons.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon › Projectile › Damage**: ~~can't damage Lead, Frozen~~
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Ballistic Missile**
**$1,350** · E $1,150 · H $1,460 · I $1,620
Total $2,425 · XP to unlock 3,000
*Fires missiles at targets within range. Missiles fly over walls and deal extra damage to MOABs and Ceramics.*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 42 → range 50
- new **Attack (BallisticMissile_BallisticMissile)**: camo ✓ · attack Through Walls yes
- new **Attack (BallisticMissile_BallisticMissile) › Weapon**: cooldown 1s
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › Lifetime**: lasts 0.6s
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire**: use Target Position yes
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion)**: pierce 40
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › Damage**: damage 3 · can't damage Black
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › Bonus damage (Moabs)**: +3 damage vs Moabs
- new **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 3 · include Children yes
- new **Attack (BallisticMissile_BallisticMissile) › Filter › FilterInvisibleSubIntel**: filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes

> [!abstract]- Full stats at 030
> - **Tower** range 50
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 5
>       - **Travel** speed 170 · lasts 1.5s
>       - **Damage** damage 1
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (BallisticMissile_BallisticMissile)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.6s
>       - **On expire** use Target Position yes
>         - **Projectile (MissileExplosion)** pierce 40
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +3 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 3 · include Children yes
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · First Strike Capability**
**$13,000** · E $11,050 · H $14,040 · I $15,600
Total $15,425 · XP to unlock 20,000
*First Strike Ability: A devastating missile strike targeting the largest Bloon on screen, plus splash damage.*
%% col-break:68 %%
**Changes** (040)
- new **Ability (First Strike Capability)**: cooldown 60s
- new **Ability (First Strike Capability) › Activates attack › Attack**: camo ✓ · range 2000 · attack Through Walls yes
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile**: max pierce 1 · pierce 1 · ignore Non Targetable yes
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › Lifetime**: lasts 0.6s
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (SingleTarget) › Projectile (SingleTarget)**: max pierce 1 · pierce 1 · ignore Non Targetable yes
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (SingleTarget) › Projectile (SingleTarget) › Lifetime**: lasts 0.1s
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (SingleTarget) › Projectile (SingleTarget) › Damage**: damage 10000 · override Distribute Blocker yes
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (Explosion) › Projectile (Explosion)**: pierce 80 · ignore Non Targetable yes
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (Explosion) › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (Explosion) › Projectile (Explosion) › Damage**: damage 350 · override Distribute Blocker yes

> [!abstract]- Full stats at 040
> - **Tower** range 50
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 5
>       - **Travel** speed 170 · lasts 1.5s
>       - **Damage** damage 1
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (BallisticMissile_BallisticMissile)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.6s
>       - **On expire** use Target Position yes
>         - **Projectile (MissileExplosion)** pierce 40
>           - **Damage** damage 3 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +3 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 3 · include Children yes
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Ability (First Strike Capability)** cooldown 60s
>     - **Attack** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1 · ignore Non Targetable yes
>           - **Lifetime** lasts 0.6s
>             - **Projectile (SingleTarget)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>               - **Lifetime** lasts 0.1s
>               - **Damage** damage 10000 · override Distribute Blocker yes
>             - **Projectile (Explosion)** pierce 80 · ignore Non Targetable yes
>               - **Lifetime** lasts 0.1s
>               - **Damage** damage 350 · override Distribute Blocker yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Pre-emptive Strike**
**$29,000** · E $24,650 · H $31,320 · I $34,800
Total $44,425 · XP to unlock 45,000
*Automatically triggers a powerful missile attack whenever MOAB-Class Bloon spawns from the Bloon entrance.*
%% col-break:68 %%
**Changes** (050)
- new **PreEmptiveStrikeLauncher**: throw Offset Y -6 · throw Offset Z 11.2 · animation State 2
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile)**: max pierce 1 · pierce 1
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › Lifetime**: lasts 0.6s
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage)**: max pierce 1 · pierce 1 · ignore Non Targetable yes
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › Damage**: damage 750
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › Lifetime**: rounds 1 · lasts 0.1s
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › On expire › Projectile (Explosion)**: pierce 100 · ignore Non Targetable yes
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › On expire › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **PreEmptiveStrikeLauncher › Projectile (PreEmptiveStrikeProjectile) › On expire › Projectile (TargetDamage) › On expire › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- **Attack (BallisticMissile_BallisticMissile) › Weapon**: cooldown 1s → cooldown 0.5s
- **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › Damage**: damage 3 → damage 10
- **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › Bonus damage (Moabs)**: +3 damage vs Moabs → +15 damage vs Moabs
- **Attack (BallisticMissile_BallisticMissile) › Weapon › Projectile › On expire › Projectile (MissileExplosion) › DamageModifierForBloonType**: damage Additive 3 → damage Additive 20
- **Ability (First Strike Capability)**: cooldown 60s → cooldown 45s
- **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (SingleTarget) › Projectile (SingleTarget) › Damage**: damage 10000 → damage 20000
- **Ability (First Strike Capability) › Activates attack › Attack › Weapon › Projectile › On expire (Explosion) › Projectile (Explosion) › Damage**: damage 350 → damage 1000

> [!abstract]- Full stats at 050
> - **Tower** range 50
> - **PreEmptiveStrikeLauncher** throw Offset Y -6 · throw Offset Z 11.2 · animation State 2
>   - **Projectile (PreEmptiveStrikeProjectile)** max pierce 1 · pierce 1
>     - **Lifetime** lasts 0.6s
>       - **Projectile (TargetDamage)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>         - **Damage** damage 750
>         - **Lifetime** rounds 1 · lasts 0.1s
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Projectile (Explosion)** pierce 100 · ignore Non Targetable yes
>             - **Damage** damage 3 · can't damage Black
>             - **Lifetime** rounds 1 · lasts 0.1s
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.75s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 5
>       - **Travel** speed 170 · lasts 1.5s
>       - **Damage** damage 1
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Attack (BallisticMissile_BallisticMissile)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 0.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.6s
>       - **On expire** use Target Position yes
>         - **Projectile (MissileExplosion)** pierce 40
>           - **Damage** damage 10 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +15 damage vs Moabs
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 20 · include Children yes
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
> - **Ability (First Strike Capability)** cooldown 45s
>     - **Attack** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1 · ignore Non Targetable yes
>           - **Lifetime** lasts 0.6s
>             - **Projectile (SingleTarget)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>               - **Lifetime** lasts 0.1s
>               - **Damage** damage 20000 · override Distribute Blocker yes
>             - **Projectile (Explosion)** pierce 80 · ignore Non Targetable yes
>               - **Lifetime** lasts 0.1s
>               - **Damage** damage 1000 · override Distribute Blocker yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Twin Guns**
**$450** · E $385 · H $485 · I $540
Total $775 · XP to unlock 150
*Added twin gun doubles attack speed, and enhances attack speed of other weapons.*
%% col-break:68 %%
**Changes** (001)
- **Attack › Weapon**: cooldown 0.75s → cooldown 0.375s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Airburst Darts**
**$1,000** · E $850 · H $1,080 · I $1,200
Total $1,775 · XP to unlock 1,000
*Airburst darts split into 3 on impact for massive popping power.*
%% col-break:68 %%
**Changes** (002)
- new **Attack › Weapon › Emission › EmissionRotationOffProjectileDirection**: starting Offset -25 · angle In Between 25 · always Centre yes
- **Attack › Weapon › Projectile**: max pierce 1
- new **Attack › Weapon › Projectile › Splits into**: fraction 1
- new **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit)**: pierce 2
- new **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit) › Travel**: speed 340 · lasts 0.2794s
- new **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon › Projectile › Splits into › Emission**: count 3
- new **Attack › Weapon › Projectile › Splits into › Emission › EmissionRotationOffProjectileDirection**: starting Offset -25 · angle In Between 25 · always Centre yes
- new **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit)**: pierce 2
- new **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit) › Travel**: speed 340 · lasts 0.2794s
- new **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon › Projectile › On expire › Emission**: count 3
- new **Attack › Weapon › Projectile › On expire › Emission › EmissionRotationOffProjectileDirection**: starting Offset -25 · angle In Between 25 · always Centre yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Triple Guns**
**$1,100** · E $935 · H $1,190 · I $1,320
Total $2,875 · XP to unlock 2,750
*Adds a third gun for even faster firing.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon**: cooldown 0.375s → cooldown 0.2512s

> [!abstract]- Full stats at 003
> - **Tower** range 42
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.2512s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>     - **Projectile** max pierce 1 · pierce 2
>       - **Travel** speed 170 · lasts 1.5s
>       - **Splits into** fraction 1
>         - **Projectile (AirburstSplit)** pierce 2
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>         - **Projectile (AirburstSplit)** pierce 2
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Armor Piercing Darts**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $5,375 · XP to unlock 10,000
*Special AP darts gain increased damage and popping power, plus additional damage to Fortified and MOAB class Bloons.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit)**: pierce 2 → pierce 5
- new **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit) › Bonus damage (Moabs)**: +1 damage vs Moabs · apply Over Max Damage yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (AirburstSplit) › Bonus damage (Fortified)**: +1 damage vs Fortified · apply Over Max Damage yes
- **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit)**: pierce 2 → pierce 5
- new **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit) › Bonus damage (Moabs)**: +1 damage vs Moabs · apply Over Max Damage yes
- new **Attack › Weapon › Projectile › On expire › Projectile (AirburstSplit) › Bonus damage (Fortified)**: +1 damage vs Fortified · apply Over Max Damage yes
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +2 damage vs Moabs
- new **Attack › Weapon › Projectile › Bonus damage (Fortified)**: +1 damage vs Fortified

> [!abstract]- Full stats at 004
> - **Tower** range 42
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.2512s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>     - **Projectile** max pierce 1 · pierce 2
>       - **Travel** speed 170 · lasts 1.5s
>       - **Splits into** fraction 1
>         - **Projectile (AirburstSplit)** pierce 5
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Bonus damage (Moabs)** +1 damage vs Moabs · apply Over Max Damage yes
>           - **Bonus damage (Fortified)** +1 damage vs Fortified · apply Over Max Damage yes
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>         - **Projectile (AirburstSplit)** pierce 5
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Bonus damage (Moabs)** +1 damage vs Moabs · apply Over Max Damage yes
>           - **Bonus damage (Fortified)** +1 damage vs Fortified · apply Over Max Damage yes
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Bonus damage (Moabs)** +2 damage vs Moabs
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Sub Commander**
**$25,000** · E $21,250 · H $27,000 · I $30,000
Total $30,375 · XP to unlock 25,000
*Adds extra pierce and damage to Commander and all Subs in its radius.*
%% col-break:68 %%
**Changes** (005)
- new **SubCommanderSupport**: applies To Owning Tower yes · pierce Increase 4 · damage Scale 2
- new **SubCommanderSupport › FilterInBaseTowerId**: base Ids MonkeySub
- **Attack › Weapon**: cooldown 0.2512s → cooldown 0.1256s
- **Attack › Weapon › Projectile › Splits into › Emission**: count 3 → count 5
- **Attack › Weapon › Projectile › On expire › Emission**: count 3 → count 5

> [!abstract]- Full stats at 005
> - **Tower** range 42
> - **SubCommanderSupport** applies To Owning Tower yes · pierce Increase 4 · damage Scale 2
>   - **FilterInBaseTowerId** base Ids MonkeySub
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.1256s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>     - **Projectile** max pierce 1 · pierce 2
>       - **Travel** speed 170 · lasts 1.5s
>       - **Splits into** fraction 1
>         - **Projectile (AirburstSplit)** pierce 5
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Bonus damage (Moabs)** +1 damage vs Moabs · apply Over Max Damage yes
>           - **Bonus damage (Fortified)** +1 damage vs Fortified · apply Over Max Damage yes
>         - **Emission** count 5
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>         - **Projectile (AirburstSplit)** pierce 5
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Bonus damage (Moabs)** +1 damage vs Moabs · apply Over Max Damage yes
>           - **Bonus damage (Fortified)** +1 damage vs Fortified · apply Over Max Damage yes
>         - **Emission** count 5
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25 · always Centre yes
>       - **Damage** damage 2 · can't damage Lead, Frozen
>       - **Bonus damage (Moabs)** +2 damage vs Moabs
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>     - **FilterInvisibleSubIntel** filter Invisible Sub Intel Model 0 yes · filter Invisible Sub Intel Model 1 yes
%% col-end %%

## Paragon

**Nautic Siege Core** · **$400,000** · E $340,000 · H $432,000 · I $480,000
*Unfathomable range, power, and synergies with other Monkey Towers and Heroes put all Bloons under assault.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 52
> - **Submerge** ability Cooldown Speed Scale 1.3 · ability Cooldown Speed Scale Global 1.2 · hero Xp Scale 1 · support Mutator Priority 2 · ability Cooldown Speed Scale Paragon 1.1 · animate On Submerge 14 · animate On Exit Submerge 6
>   - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>     - **Weapon (WeaponDamage)** cooldown 0.28s
>       - **Projectile (Pulse)** pierce 1000
>         - **FilterOutTag** tag ReactorDamageParagon
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **Damage** damage 250
>         - **Bonus damage (Ceramic)** +250 damage vs Ceramic
>         - **Bonus damage (Boss)** +250 damage vs Boss
>           - **FilterOutTag** tag ReactorDamageParagon
>         - **AddTagToBloon** bloon Tag ReactorDamageParagon · layers ∞ · lasts 0.28s
>       - **WeaponRateMin** min 0.28
>   - **MonkeySubParagonSupport** sub Bonus Damage Multiplier 6 · sub Bonus Pierce Multiplier 2 · hero Bonus Damage Multiplier 5 · hero Bonus Pierce Multiplier 2 · hero Rate Multiplier 1.3 · hero Xp Multiplier 5
> - **LinkProjectileRadiusToTowerRange (MonkeySub-Paragon)** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 1000
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **RemoveBloonModifiers** cleanse Camo yes
> - **LinkProjectileRadiusToTowerRange (MonkeySub-Paragon) #2** base Tower Range 52 · display Radius 50
>   - **Projectile (Pulse)** pierce 1000
>     - **FilterOutTag** tag ReactorDamageParagon
>     - **Lifetime** rounds 1 · lasts 0.1s
>     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>     - **Damage** damage 250
>     - **Bonus damage (Ceramic)** +250 damage vs Ceramic
>     - **Bonus damage (Boss)** +250 damage vs Boss
>       - **FilterOutTag** tag ReactorDamageParagon
>     - **AddTagToBloon** bloon Tag ReactorDamageParagon · layers ∞ · lasts 0.28s
> - **PreEmptiveStrikeLauncher** throw Offset X 8.5 · throw Offset Y 12 · throw Offset Z 37 · throw Offset Second X -8.5 · throw Offset Second Y 12 · throw Offset Second Z 37 · animation State 11 · animation State Second 12
>   - **Projectile (PreEmptiveStrikeProjectile)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>     - **Lifetime** rounds 1 · lasts 0.6s
>       - **Projectile (TargetDamage)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>         - **Damage** damage 1000
>         - **Lifetime** rounds 1 · lasts 0.1s
>           - **Projectile (Explosion)** pierce 10 · ignore Non Targetable yes
>             - **Damage** damage 350
>             - **Lifetime** rounds 1 · lasts 0.1s
>         - **Bonus damage (Ceramic)** +1000 damage vs Ceramic
>         - **Bonus damage (Boss)** +20000 damage vs Boss
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.15s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>       - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 170 · lasts 2.941s
>       - **Splits into** fraction 1
>         - **Projectile (AirburstSplit)** pierce 9
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 40
>           - **Bonus damage (Moabs)** +80 damage vs Moabs
>           - **Bonus damage (Boss)** +100 damage vs Boss
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25
>         - **Projectile (AirburstSplit)** pierce 9
>           - **Travel** speed 340 · lasts 0.2794s
>           - **Damage** damage 40
>           - **Bonus damage (Moabs)** +80 damage vs Moabs
>           - **Bonus damage (Boss)** +100 damage vs Boss
>         - **Emission** count 3
>           - **EmissionRotationOffProjectileDirection** starting Offset -25 · angle In Between 25
>       - **Damage** damage 40
>       - **Seeking** distance 9999 · track New Targets yes · max Seek Angle 180 · turn Rate 360
>       - **Bonus damage (Moabs)** +160 damage vs Moabs
>       - **Bonus damage (Boss)** +200 damage vs Boss
> - **Attack (SubmergedAttack_SubmergeAttack)** camo ✓ · range 2000
>   - **Weapon (WeaponDamage)** cooldown 0.28s
>     - **Projectile (Pulse)** pierce 1000
>       - **FilterOutTag** tag ReactorDamageParagon
>       - **Lifetime** rounds 1 · lasts 0.1s
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>       - **Damage** damage 250
>       - **Bonus damage (Ceramic)** +250 damage vs Ceramic
>       - **Bonus damage (Boss)** +250 damage vs Boss
>         - **FilterOutTag** tag ReactorDamageParagon
>       - **AddTagToBloon** bloon Tag ReactorDamageParagon · layers ∞ · lasts 0.28s
>     - **WeaponRateMin** min 0.28
> - **MonkeySubParagonSupport** sub Bonus Damage Multiplier 6 · sub Bonus Pierce Multiplier 2 · hero Bonus Damage Multiplier 5 · hero Bonus Pierce Multiplier 2 · hero Rate Multiplier 1.3 · hero Xp Multiplier 5
> - **Ability (Final Strike)** cooldown 240s
>   - **FinalStrike** countdown 15.05 · launch Rate 0.2 · throw Offset Y 25 · throw Offset Z -7 · countdown Animation State Submerged 7 · countdown Animation State Unsubmerged 10 · launch Animation State Submerged 13 · launch Animation State Unsubmerged 9 · missile Launch Time 7
>     - **Projectile (FinalStrikeProjectile)** max pierce 1 · pierce 1 · ignore Non Targetable yes
>       - **Lifetime** rounds 1 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 30 · ignore Non Targetable yes
>           - **Lifetime** rounds 1 · lasts 0.05s
>             - **Projectile (Aftershock)** pierce 120 · ignore Non Targetable yes
>               - **Lifetime** rounds 1 · lasts 0.05s
>               - **Slow** layers ∞ · lasts 15s
>               - **Damage** damage 15000
>               - **CreateProjectilesOnTrackOnExpire** count 5 · range 60
>                 - **Projectile (Fallout)** pierce 60 · ignore Non Targetable yes
>                   - **Lifetime** rounds ∞ · use Round Time yes · lasts 36s
>                   - **Damage** damage 10
>                   - **Bonus damage (Moabs)** +90 damage vs Moabs
>                   - **RefreshPierce** every 0.1
>                   - **ClearHitBloons** every 0.1
>           - **Damage** damage 60000
