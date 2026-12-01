---
tags:
  - btd6/tower
  - btd6/tower/support
category: "Support"
cost: 1000
cost_hard: 1080
range: 34
damage: 1
pierce: 5
cooldown: 1.75
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Bigger Stacks
  - White Hot Spikes
  - Spiked Balls
  - Spiked Mines
  - Super Mines
path_2:
  - Faster Production
  - Even Faster Production
  - MOAB SHREDR
  - Spike Storm
  - Carpet of Spikes
path_3:
  - Long Reach
  - Directed Spikes
  - Long Life Spikes
  - Deadly Spikes
  - Perma-Spike
paragon: "Mega Massive Munitions Factory"
---

# Spike Factory

[[Bloons TD 6]] › [[Towers]] · **Support** · game data v57.4

> [!summary] At a glance
> *Automatically generates piles of Road Spikes on the nearby track. Excellent last line of defense.*
> **Cost** **$1,000** · E $850 · H $1,080 · I $1,200 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 34 · **Damage** 1 · **Pierce** 5 · **Cooldown** 1.75s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 34
- **Attack** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 1.75s
    - **Projectile** pierce 5 · check Collision Interval 0.0833
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Lifetime** use Round Time yes · lasts 50s
        - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
      - **ClearHitBloons** every 0.001
      - **FadeProjectile** start Fading At 48
      - **ArriveAtTarget** time To Take 0.9
      - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
  - **TargetTrack** max Offset 3
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Bigger Stacks $800 → White Hot Spikes $600 → Spiked Balls $2,300 → Spiked Mines $9,500 → Super Mines $125,000
  total for 500: $139,200
- **Path 2** Faster Production $600 → Even Faster Production $800 → MOAB SHREDR $2,500 → Spike Storm $7,000 → Carpet of Spikes $41,000
  total for 050: $52,900
- **Path 3** Long Reach $150 → Directed Spikes $400 → Long Life Spikes $1,300 → Deadly Spikes $3,600 → Perma-Spike $30,000
  total for 005: $36,450
- **Paragon** [[#Paragon|Mega Massive Munitions Factory]] $750,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Stacks**
**$800** · E $680 · H $865 · I $960
Total $1,800 · XP to unlock 170
*Creates larger piles of spikes per shot.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile**: pierce 5 → pierce 10
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · White Hot Spikes**
**$600** · E $510 · H $650 · I $720
Total $2,400 · XP to unlock 600
*Cuts through Lead Bloons and Frozen Bloons.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon › Projectile › Damage**: ~~can't damage Lead, Frozen~~
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Spiked Balls**
**$2,300** · E $1,955 · H $2,485 · I $2,760
Total $4,700 · XP to unlock 2,400
*Produces spiked balls that do extra damage to Ceramic and Fortified Bloons.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile**: pierce 10 → pierce 11
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2
- new **Attack › Weapon › Projectile › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 3 · include Children yes
- new **Attack › Weapon › Projectile › Bonus damage (Fortified)**: +1 damage vs Fortified

> [!abstract]- Full stats at 300
> - **Tower** range 34
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.75s
>     - **Projectile** pierce 11 · check Collision Interval 0.0833
>       - **Damage** damage 2
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 3 · include Children yes
>       - **Bonus damage (Fortified)** +1 damage vs Fortified
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Spiked Mines**
**$9,500** · E $8,075 · H $10,260 · I $11,400
Total $14,200 · XP to unlock 15,000
*Spiked mines explode violently when they lose all their spikes.*
%% col-break:68 %%
**Changes** (400)
- **Attack › Weapon › Projectile**: pierce 11 → pierce 18
- new **Attack › Weapon › Projectile › Splits into**: fraction 1
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion)**: pierce 30
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 10 · can't damage Black
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon**: layers ∞ · lasts 6.05s
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 10 · can't damage Purple · every 2 · is Fire Based yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Fortified)**: +3 damage vs Fortified
- **Attack › Weapon › Projectile › DamageModifierForBloonType**: damage Additive 3 → damage Additive 6
- **Attack › Weapon › Projectile › Bonus damage (Fortified)**: +1 damage vs Fortified → +3 damage vs Fortified
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion)**: pierce 30
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Damage**: damage 10 · can't damage Black
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Applies to bloon**: layers ∞ · lasts 6.05s
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 10 · can't damage Purple · every 2 · is Fire Based yes
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
- new **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Bonus damage (Fortified)**: +3 damage vs Fortified

> [!abstract]- Full stats at 400
> - **Tower** range 34
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.75s
>     - **Projectile** pierce 18 · check Collision Interval 0.0833
>       - **Damage** damage 2
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 30
>           - **Damage** damage 10 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers ∞ · lasts 6.05s
>             - **Damage over time** damage 10 · can't damage Purple · every 2 · is Fire Based yes
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
>           - **Bonus damage (Fortified)** +3 damage vs Fortified
>       - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 6 · include Children yes
>       - **Bonus damage (Fortified)** +3 damage vs Fortified
>         - **Projectile (Explosion)** pierce 30
>           - **Damage** damage 10 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers ∞ · lasts 6.05s
>             - **Damage over time** damage 10 · can't damage Purple · every 2 · is Fire Based yes
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 2 · include Children yes
>           - **Bonus damage (Fortified)** +3 damage vs Fortified
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Super Mines**
**$125,000** · E $106,250 · H $135,000 · I $150,000
Total $139,200 · XP to unlock 32,500
*Creates gigantic exploding spiked mines that can wipe out almost anything.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon**: cooldown 1.75s → cooldown 3.5s
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 50
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion)**: pierce 30 → pierce 60
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 10 → damage 1000 · ~~can't damage Black~~
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 10 → damage 2500
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Fortified)**: +3 damage vs Fortified → +250 damage vs Fortified
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › DamageModifierForBloonType**: damage Additive 2 → damage Additive 500
- **Attack › Weapon › Projectile › DamageModifierForBloonType**: damage Additive 6 → damage Additive 30
- **Attack › Weapon › Projectile › Bonus damage (Fortified)**: +3 damage vs Fortified → +15 damage vs Fortified
- **Attack › Weapon › Projectile › On expire › Projectile (Explosion)**: pierce 30 → pierce 60
- **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Damage**: damage 10 → damage 1000 · ~~can't damage Black~~
- **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 10 → damage 2500
- **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › Bonus damage (Fortified)**: +3 damage vs Fortified → +250 damage vs Fortified
- **Attack › Weapon › Projectile › On expire › Projectile (Explosion) › DamageModifierForBloonType**: damage Additive 2 → damage Additive 500
- new **Attack › Weapon › Projectile › On pierce used up**: pierce Interval 1 · count ∞
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (SmallExplosion)**: pierce 30
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (SmallExplosion) › Damage**: damage 20
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (SmallExplosion) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (SmallExplosion) › DamageModifierForBloonType**: bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 15 · include Children yes
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (SmallExplosion) › Bonus damage (Fortified)**: +5 damage vs Fortified

> [!abstract]- Full stats at 500
> - **Tower** range 34
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 3.5s
>     - **Projectile** pierce 18 · check Collision Interval 0.0833
>       - **Damage** damage 50
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 60
>           - **Damage** damage 1000
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers ∞ · lasts 6.05s
>             - **Damage over time** damage 2500 · can't damage Purple · every 2 · is Fire Based yes
>           - **Bonus damage (Fortified)** +250 damage vs Fortified
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 500 · include Children yes
>       - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 30 · include Children yes
>       - **Bonus damage (Fortified)** +15 damage vs Fortified
>         - **Projectile (Explosion)** pierce 60
>           - **Damage** damage 1000
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers ∞ · lasts 6.05s
>             - **Damage over time** damage 2500 · can't damage Purple · every 2 · is Fire Based yes
>           - **Bonus damage (Fortified)** +250 damage vs Fortified
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 500 · include Children yes
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **On pierce used up** pierce Interval 1 · count ∞
>         - **Projectile (SmallExplosion)** pierce 30
>           - **Damage** damage 20
>           - **Lifetime** lasts 0.1s
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 15 · include Children yes
>           - **Bonus damage (Fortified)** +5 damage vs Fortified
>   - **TargetTrack** max Offset 3
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Production**
**$600** · E $510 · H $650 · I $720
Total $1,600 · XP to unlock 180
*Rapidly increases production rate.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon**: cooldown 1.75s → cooldown 1.4s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Even Faster Production**
**$800** · E $680 · H $865 · I $960
Total $2,400 · XP to unlock 650
*Increases production rate even more.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon**: cooldown 1.4s → cooldown 1.05s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · MOAB SHREDR**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $4,900 · XP to unlock 2,500
*Super-Hard-Rending-Engine-Driven-Razors shred MOAB-Class Bloons.*
%% col-break:68 %%
**Changes** (030)
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs

> [!abstract]- Full stats at 030
> - **Tower** range 34
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.05s
>     - **Projectile** pierce 5 · check Collision Interval 0.0833
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **Bonus damage (Moabs)** +7 damage vs Moabs
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Spike Storm**
**$7,000** · E $5,950 · H $7,560 · I $8,400
Total $11,900 · XP to unlock 11,000
*Spike Storm ability: Shoots out a thick layer of spikes over the entire track.*
%% col-break:68 %%
**Changes** (040)
- new **Ability (Spike Storm)**: cooldown 50s
- new **Ability (Spike Storm) › Activates attack**: end On Round End yes · lasts 2s
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile**: pierce 5
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › TargetTrack**: max Offset 3
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile**: pierce 5
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › TargetTrack**: max Offset 3
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile**: pierce 5
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › TargetTrack**: max Offset 3
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile**: pierce 5
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › TargetTrack**: max Offset 3

> [!abstract]- Full stats at 040
> - **Tower** range 34
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.05s
>     - **Projectile** pierce 5 · check Collision Interval 0.0833
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **Bonus damage (Moabs)** +7 damage vs Moabs
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
> - **Ability (Spike Storm)** cooldown 50s
>   - **Activates attack** end On Round End yes · lasts 2s
>     - **Attack (SpikeStorm_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 5
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (1)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 5
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (2)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 5
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (3)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 5
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Carpet of Spikes**
**$41,000** · E $34,850 · H $44,280 · I $49,200
Total $52,900 · XP to unlock 35,000
*Regularly sets a carpet of spikes over the whole track.*
%% col-break:68 %%
**Changes** (050)
- **Tower**: range 34 → range 50
- new **ActivateAbilityAfterInterval**: every 15
- new **ActivateAbilityAfterInterval › Ability (Spike Storm)**: cooldown 50s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack**: end On Round End yes · lasts 2s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile**: pierce 10
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead, Frozen
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › TargetTrack**: max Offset 3
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile**: pierce 10
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead, Frozen
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › TargetTrack**: max Offset 3
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile**: pierce 10
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead, Frozen
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › TargetTrack**: max Offset 3
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm)**: camo ✓ · range 2000 · attack Through Walls yes
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon**: fire Between Rounds yes · cooldown 0.04s
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile**: pierce 10
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead, Frozen
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › Bonus damage (Moabs)**: +7 damage vs Moabs
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › AgeRandom**: rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › AgeRandom › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › FadeProjectile**: start Fading At 68
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › EndOfRoundClearBypass**: game Modes Apopalypse · game Modes List Apopalypse
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › WeaponRateMin**: min 0.04
- new **ActivateAbilityAfterInterval › Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › TargetTrack**: max Offset 3
- **Attack › Weapon**: cooldown 1.05s → cooldown 0.525s
- **Attack › Weapon › Projectile**: pierce 5 → pierce 10
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile**: pierce 5 → pierce 10
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm_SpikeStorm) › Weapon › Projectile › AgeRandom**: min Lifespan 9 → min Lifespan 18 · max Lifespan 11 → max Lifespan 22
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile**: pierce 5 → pierce 10
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (1)_SpikeStorm) › Weapon › Projectile › AgeRandom**: min Lifespan 9 → min Lifespan 18 · max Lifespan 11 → max Lifespan 22
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile**: pierce 5 → pierce 10
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (2)_SpikeStorm) › Weapon › Projectile › AgeRandom**: min Lifespan 9 → min Lifespan 18 · max Lifespan 11 → max Lifespan 22
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile**: pierce 5 → pierce 10
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Ability (Spike Storm) › Activates attack › Attack (SpikeStorm (3)_SpikeStorm) › Weapon › Projectile › AgeRandom**: min Lifespan 9 → min Lifespan 18 · max Lifespan 11 → max Lifespan 22

> [!abstract]- Full stats at 050
> - **Tower** range 50
> - **ActivateAbilityAfterInterval** every 15
>   - **Ability (Spike Storm)** cooldown 50s
>     - **Activates attack** end On Round End yes · lasts 2s
>       - **Attack (SpikeStorm_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>         - **Weapon** fire Between Rounds yes · cooldown 0.04s
>           - **Projectile** pierce 10
>             - **Damage** damage 3 · can't damage Lead, Frozen
>             - **ClearHitBloons** every 0.001
>             - **Bonus damage (Moabs)** +7 damage vs Moabs
>             - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>               - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>             - **FadeProjectile** start Fading At 68
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **WeaponRateMin** min 0.04
>         - **TargetTrack** max Offset 3
>       - **Attack (SpikeStorm (1)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>         - **Weapon** fire Between Rounds yes · cooldown 0.04s
>           - **Projectile** pierce 10
>             - **Damage** damage 3 · can't damage Lead, Frozen
>             - **ClearHitBloons** every 0.001
>             - **Bonus damage (Moabs)** +7 damage vs Moabs
>             - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>               - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>             - **FadeProjectile** start Fading At 68
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **WeaponRateMin** min 0.04
>         - **TargetTrack** max Offset 3
>       - **Attack (SpikeStorm (2)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>         - **Weapon** fire Between Rounds yes · cooldown 0.04s
>           - **Projectile** pierce 10
>             - **Damage** damage 3 · can't damage Lead, Frozen
>             - **ClearHitBloons** every 0.001
>             - **Bonus damage (Moabs)** +7 damage vs Moabs
>             - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>               - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>             - **FadeProjectile** start Fading At 68
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **WeaponRateMin** min 0.04
>         - **TargetTrack** max Offset 3
>       - **Attack (SpikeStorm (3)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>         - **Weapon** fire Between Rounds yes · cooldown 0.04s
>           - **Projectile** pierce 10
>             - **Damage** damage 3 · can't damage Lead, Frozen
>             - **ClearHitBloons** every 0.001
>             - **Bonus damage (Moabs)** +7 damage vs Moabs
>             - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>               - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>             - **FadeProjectile** start Fading At 68
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **WeaponRateMin** min 0.04
>         - **TargetTrack** max Offset 3
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.525s
>     - **Projectile** pierce 10 · check Collision Interval 0.0833
>       - **Damage** damage 3 · can't damage Lead, Frozen
>       - **Lifetime** use Round Time yes · lasts 50s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **Bonus damage (Moabs)** +7 damage vs Moabs
>       - **FadeProjectile** start Fading At 48
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
> - **Ability (Spike Storm)** cooldown 50s
>   - **Activates attack** end On Round End yes · lasts 2s
>     - **Attack (SpikeStorm_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 10
>           - **Damage** damage 3 · can't damage Lead, Frozen
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (1)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 10
>           - **Damage** damage 3 · can't damage Lead, Frozen
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (2)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 10
>           - **Damage** damage 3 · can't damage Lead, Frozen
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
>     - **Attack (SpikeStorm (3)_SpikeStorm)** camo ✓ · range 2000 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 0.04s
>         - **Projectile** pierce 10
>           - **Damage** damage 3 · can't damage Lead, Frozen
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +7 damage vs Moabs
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 18 · max Lifespan 22
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **FadeProjectile** start Fading At 68
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **WeaponRateMin** min 0.04
>       - **TargetTrack** max Offset 3
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Long Reach**
**$150** · E $130 · H $160 · I $180
Total $1,150 · XP to unlock 120
*Increases range for spike pile drops, plus piles last longer.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 34 → range 42
- **Attack › Weapon › Projectile › Lifetime**: lasts 50s → lasts 100s
- **Attack › Weapon › Projectile › FadeProjectile**: start Fading At 48 → start Fading At 98
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Directed Spikes**
**$400** · E $340 · H $430 · I $480
Total $1,550 · XP to unlock 550
%% col-break:68 %%
**Changes** (002)
- new **StartOfRoundRateBuff**: modifier 0.25 · duration 3
- new **Attack › CloseTargetTrack**: max Offset 3
- new **Attack › SmartTargetTrack**: max Offset 3
- new **Attack › AutoTargetTrack**: max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Long Life Spikes**
**$1,300** · E $1,105 · H $1,405 · I $1,560
Total $2,850 · XP to unlock 2,100
*Spikes last much longer and can carry over one round.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon › Projectile › Lifetime**: rounds 1 · lasts 100s → lasts 140s
- **Attack › Weapon › Projectile › FadeProjectile**: start Fading At 98 → start Fading At 138

> [!abstract]- Full stats at 003
> - **Tower** range 42
> - **StartOfRoundRateBuff** modifier 0.25 · duration 3
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.75s
>     - **Projectile** pierce 5 · check Collision Interval 0.0833
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Lifetime** rounds 1 · use Round Time yes · lasts 140s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **FadeProjectile** start Fading At 138
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
>   - **CloseTargetTrack** max Offset 3
>   - **SmartTargetTrack** max Offset 3
>   - **AutoTargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Deadly Spikes**
**$3,600** · E $3,060 · H $3,890 · I $4,320
Total $6,450 · XP to unlock 9,000
*Extra deadly spikes can pop through 3 layers per spike and last another round.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 3
- **Attack › Weapon › Projectile › Lifetime**: rounds 1 → rounds 2

> [!abstract]- Full stats at 004
> - **Tower** range 42
> - **StartOfRoundRateBuff** modifier 0.25 · duration 3
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.75s
>     - **Projectile** pierce 5 · check Collision Interval 0.0833
>       - **Damage** damage 3 · can't damage Lead, Frozen
>       - **Lifetime** rounds 2 · use Round Time yes · lasts 140s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **FadeProjectile** start Fading At 138
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
>   - **CloseTargetTrack** max Offset 3
>   - **SmartTargetTrack** max Offset 3
>   - **AutoTargetTrack** max Offset 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Perma-Spike**
**$30,000** · E $25,500 · H $32,400 · I $36,000
Total $36,450 · XP to unlock 29,500
*High damage spikes become almost permanent.*
%% col-break:68 %%
**Changes** (005)
- **StartOfRoundRateBuff**: duration 3 → duration 10
- **Attack › Weapon**: cooldown 1.75s → cooldown 6.062s
- **Attack › Weapon › Projectile**: pierce 5 → pierce 50
- **Attack › Weapon › Projectile › Damage**: damage 3 → damage 10
- **Attack › Weapon › Projectile › Lifetime**: rounds 2 → rounds 3 · lasts 140s → lasts 300s
- **Attack › Weapon › Projectile › FadeProjectile**: start Fading At 138 → start Fading At 348

> [!abstract]- Full stats at 005
> - **Tower** range 42
> - **StartOfRoundRateBuff** modifier 0.25 · duration 10
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 6.062s
>     - **Projectile** pierce 50 · check Collision Interval 0.0833
>       - **Damage** damage 10 · can't damage Lead, Frozen
>       - **Lifetime** rounds 3 · use Round Time yes · lasts 300s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **FadeProjectile** start Fading At 348
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>   - **TargetTrack** max Offset 3
>   - **CloseTargetTrack** max Offset 3
>   - **SmartTargetTrack** max Offset 3
>   - **AutoTargetTrack** max Offset 3
%% col-end %%

## Paragon

**Mega Massive Munitions Factory** · **$750,000** · E $637,500 · H $810,000 · I $900,000
*A factory of explosive spike Bloon annihilation.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 42
> - **SpikeParagonDamageZone** objects To Place cc5be1dda4451bf4f8906d06ae461cdb, 3510a2d0545924b42ae85ec6eb7f094f, a657613824ad01745bbc4d68de385cb1, d9b1af7062c23ed4a8e31bd6d49f840f · spacing Min 12 · spacing Max 15 · scale Min 0.8 · scale Max 1.2 · offset Max 1 · circle Radius 2000 · generate Radius 5 · time 120 · amount Per Frame 0.2778 · max Scale 1 · scale Time 0.5 · max Scale Vector 1 · min Proj Speed 9 · max Proj Speed 15
>   - **DamageOverTimeZone** is Global yes · only Affect Onscreen yes
>     - **DamageOverTimeCustom** damage 30 · every 0.5 · trigger Immediate yes · bloon Tags List Boss, Moabs · multiplier 1
>       - **Bonus damage (Boss)** +800 damage vs Boss · apply Over Max Damage yes
>       - **Bonus damage (Moabs)** +300 damage vs Moabs · apply Over Max Damage yes
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 11s
>     - **Projectile** pierce 50 · check Collision Interval 0.0833
>       - **Damage** damage 100
>       - **Lifetime** rounds 4 · use Round Time yes · lasts 300s
>         - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **ClearHitBloons** every 0.001
>       - **CreateProjectilesOnTrackOnExhaustFraction** fraction 1 · range 42 · amt Of Emissions 10
>         - **Projectile (MiniSpike)** pierce 10
>           - **Damage** damage 40
>           - **AgeRandom** rounds 1 · use Round Time yes · lasts -1s · min Lifespan 9 · max Lifespan 11
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **ClearHitBloons** every 0.001
>           - **Bonus damage (Moabs)** +200 damage vs Moabs
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>         - **Projectile (SmallExplosion)** pierce 30
>           - **Damage** damage 120
>           - **Lifetime** lasts 0.1s
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 240 · include Children yes
>           - **Bonus damage (Fortified)** +240 damage vs Fortified
>       - **ArriveAtTarget** time To Take 0.9
>       - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>       - **On pierce used up** pierce Interval 1 · count ∞
>         - **Projectile (SmallExplosion)** pierce 30
>           - **Damage** damage 120
>           - **Lifetime** lasts 0.1s
>           - **DamageModifierForBloonType** bloon Id Ceramic · bloon Ids Ceramic · damage Multiplier 1 · damage Additive 240 · include Children yes
>           - **Bonus damage (Fortified)** +240 damage vs Fortified
>       - **FadeProjectile** start Fading At 48
>       - **Bonus damage (Moabs)** +480 damage vs Moabs · must Include All Tags yes
>   - **TargetTrack** max Offset 3
>   - **CloseTargetTrack** max Offset 3
>   - **SmartTargetTrack** max Offset 3
>   - **AutoTargetTrack** max Offset 3
> - **Ability (Controlled Burst)** cooldown 15s
>   - **Attack speed boost** multiplier 0.25 · lasts 15s
> - **Ability (Spikeageddon)** cooldown 75s
>   - **Spikeaggedon** explode Projectiles Animation State 5
>     - **Projectile (SpikeageddonPathProjectile)** pierce 9999
>       - **Lifetime** rounds ∞ · lasts ∞s
>       - **TravelAlongPath** reverse yes · speed 100 · lasts 1e+05s
>       - **CreateProjectilesAlongPathWhenClose** range 15 · amount Of Projectiles Per Path 25 · projectile Landing Effect Delay 0.3 · projectile Creation Delay 0.3 · fire Projectile Animation State 3
>         - **Projectile (SpikeageddonSpikePile)** max pierce 1 · pierce 1
>           - **ClearHitBloons** every 0.001
>           - **ArriveAtTarget** time To Take 1
>           - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>             - **Projectile (SmallExplosion)** pierce 120
>               - **Damage** damage 10000
>               - **Lifetime** lasts 0.1s
>               - **Bonus damage (Fortified)** +5000 damage vs Fortified
>               - **Bonus damage (Moabs)** +25000 damage vs Moabs
>           - **Lifetime** rounds 4 · use Round Time yes · lasts 400s
>             - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>           - **CreateProjectilesOnTrackOnExhaustFraction** fraction 1 · range 10 · amt Of Emissions 3
>             - **Projectile (MiniSpike)** pierce 10
>               - **Damage** damage 100
>               - **ClearHitBloons** every 0.001
>               - **Bonus damage (Moabs)** +250 damage vs Moabs
>               - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>               - **Lifetime** rounds 4 · use Round Time yes · lasts 300s
>                 - **EndOfRoundClearBypass** game Modes Apopalypse · game Modes List Apopalypse
>               - **Bonus damage (Fortified)** +50 damage vs Fortified
>           - **On pierce used up** pierce Interval 1 · count ∞
>             - **Projectile (SmallExplosion)** pierce 120
>               - **Damage** damage 10000
>               - **Lifetime** lasts 0.1s
>               - **Bonus damage (Fortified)** +5000 damage vs Fortified
>               - **Bonus damage (Moabs)** +25000 damage vs Moabs
