---
tags:
  - btd6/tower
  - btd6/tower/magic
category: "Magic"
cost: 400
cost_hard: 430
range: 35
damage: 1
pierce: 1
cooldown: 1.1
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Hard Thorns
  - Heart of Thunder
  - Druid of the Storm
  - Ball Lightning
  - Monarch of Storms
path_2:
  - Thorn Swarm
  - Heart of Oak
  - Druid of the Jungle
  - Jungle's Bounty
  - Spirit of the Forest
path_3:
  - Druidic Reach
  - Heart of Vengeance
  - Druid of Wrath
  - Poplust
  - Avatar of Wrath
paragon: "Root of all Nature"
---

# Druid

[[Bloons TD 6]] › [[Towers]] · **Magic** · game data v57.4

> [!summary] At a glance
> *Creates a blast of thorns for each attack. Upgrades can call forth powers of the Jungle, Storm or Wrath.*
> **Cost** **$400** · E $340 · H $430 · I $480 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 35 · **Damage** 1 · **Pierce** 1 · **Cooldown** 1.1s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 35
- **Attack** camo ✗
  - **Weapon** cooldown 1.1s
    - **Emission** spread 25° · count 5 · start Offset 4
    - **Projectile (BaseProjectile)** pierce 1
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 340 · lasts 0.3s
      - **RemoveBloonModifiers** cleanse Only If Damaged yes
    - **Offset** range 45
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Hard Thorns $350 → Heart of Thunder $850 → Druid of the Storm $1,700 → Ball Lightning $4,500 → Monarch of Storms $60,000
  total for 500: $67,800
- **Path 2** Thorn Swarm $250 → Heart of Oak $350 → Druid of the Jungle $1,050 → Jungle's Bounty $4,900 → Spirit of the Forest $35,000
  total for 050: $41,950
- **Path 3** Druidic Reach $100 → Heart of Vengeance $300 → Druid of Wrath $600 → Poplust $2,350 → Avatar of Wrath $45,000
  total for 005: $48,750
- **Paragon** [[#Paragon|Root of all Nature]] $475,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Hard Thorns**
**$350** · E $300 · H $380 · I $420
Total $750 · XP to unlock 150
*Hard thorns can pop 2 Bloons each and pop any Bloon type.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 1 → pierce 2
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: ~~can't damage Lead, Frozen~~
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Heart of Thunder**
**$850** · E $725 · H $920 · I $1,020
Total $1,600 · XP to unlock 750
*Unleashes regular blasts of forked lightning that arc from Bloon to Bloon.*
%% col-break:68 %%
**Changes** (200)
- new **Attack › Weapon (Lightning)**: cooldown 2.3s
- new **Attack › Weapon (Lightning) › Projectile (LightningProj)**: max pierce 5 · pierce 5
- new **Attack › Weapon (Lightning) › Projectile (LightningProj) › Damage**: damage 2 · can't damage Purple
- new **Attack › Weapon (Lightning) › Projectile (LightningProj) › Lightning**: splits 2 · split Range 86 · delay 0.05
- new **Attack › Weapon (Lightning) › Projectile (LightningProj) › RemoveBloonModifiers**: cleanse Only If Damaged yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Druid of the Storm**
**$1,700** · E $1,445 · H $1,835 · I $2,040
Total $3,300 · XP to unlock 2,500
*Gusts of wind blow Bloons off the track away from the exit.*
%% col-break:68 %%
**Changes** (300)
- new **Attack (TornadoAttack)**: camo ✗
- new **Attack (TornadoAttack) › Weapon (Tornado)**: cooldown 2.5s
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile**: pierce 35
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › FilterMutatedTarget**: mutation Ids Wind
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › FilterOutTag (Projectile)**: tag Ddt
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › FilterOutTag (Projectile) #2**: tag Moabs
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 12
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Damage**: can't damage White, Purple
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Travel**: speed 72 · lasts 1.042s
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Filter › FilterMutatedTarget**: mutation Ids Wind
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Filter › FilterOutTag (Projectile)**: tag Ddt
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Moabs
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 12
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Wind**: distance Min 100 · distance Max 200 · chance 1 · speed Multiplier 1
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › RemoveBloonModifiers**: cleanse Only If Damaged yes
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 160
- new **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › CollideExtraPierceReduction**: bloon Tag Ceramic · extra Amount 1
- new **Attack (TornadoAttack) › Filter › FilterOutTag**: tag Moabs

> [!abstract]- Full stats at 300
> - **Tower** range 35
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 2
>       - **Damage** damage 1
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>     - **Offset** range 45
>   - **Weapon (Lightning)** cooldown 2.3s
>     - **Projectile (LightningProj)** max pierce 5 · pierce 5
>       - **Damage** damage 2 · can't damage Purple
>       - **Lightning** splits 2 · split Range 86 · delay 0.05
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
> - **Attack (TornadoAttack)** camo ✗
>   - **Weapon (Tornado)** cooldown 2.5s
>     - **Projectile** pierce 35
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (Projectile)** tag Ddt
>       - **FilterOutTag (Projectile) #2** tag Moabs
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Damage** can't damage White, Purple
>       - **Travel** speed 72 · lasts 1.042s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (Projectile)** tag Ddt
>         - **FilterOutTag (Projectile) #2** tag Moabs
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Wind** distance Min 100 · distance Max 200 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 160
>       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>     - **FilterOutTag** tag Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Ball Lightning**
**$4,500** · E $3,825 · H $4,860 · I $5,400
Total $7,800 · XP to unlock 12,000
*Able to perceive Camo Bloons. Creates powerful balls of lightning that can freeze Bloons. Additional lightning bolts arc off main attack to nearby Bloons.*
%% col-break:68 %%
**Changes** (400)
- **Attack**: camo ✗ → camo ✓
- new **Attack › Weapon (BallLightning)**: cooldown 6s
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile)**: pierce ∞
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › FilterBloonIfDamageType (FilterWhiteIfDamageType)**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › FilterBloonIfDamageType (FilterPurpleIfDamageType)**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Travel**: speed 24 · lasts 3.75s
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Filter › FilterBloonIfDamageType (FilterWhiteIfDamageType)**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Filter › FilterBloonIfDamageType (FilterPurpleIfDamageType)**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval**: only If Has Target yes · range 43 · target Type Random
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj)**: max pierce 5 · pierce 5
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › Damage**: damage 3 · can't damage Purple
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › Lightning**: splits 2 · split Range 43 · delay 0.05
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › RemoveBloonModifiers**: cleanse Only If Damaged yes
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Freeze**: layers 4 · percent Chance To Freeze 1 · lasts 4.5s
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Freeze › Damage**: can't damage White, Purple
- new **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › Damage**: can't damage White, Purple
- **Attack › Weapon (Lightning) › Projectile (LightningProj) › Damage**: damage 2 → damage 3
- **Attack (TornadoAttack)**: camo ✗ → camo ✓
- **Attack (TornadoAttack) › Weapon (Tornado) › Projectile**: pierce 35 → pierce 60
- **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › Wind**: distance Min 100 → distance Min 150 · distance Max 200 → distance Max 250
- removed **Attack (TornadoAttack) › Weapon (Tornado) › Projectile › CollideExtraPierceReduction**

> [!abstract]- Full stats at 400
> - **Tower** range 35
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 2
>       - **Damage** damage 1
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>     - **Offset** range 45
>   - **Weapon (BallLightning)** cooldown 6s
>     - **Projectile (SpawningProjectile)** pierce ∞
>       - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>       - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>       - **Travel** speed 24 · lasts 3.75s
>         - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>         - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>       - **CreateProjectileOnInterval** only If Has Target yes · range 43 · target Type Random
>         - **Projectile (BallLightningProj)** max pierce 5 · pierce 5
>           - **Damage** damage 3 · can't damage Purple
>           - **Lightning** splits 2 · split Range 43 · delay 0.05
>           - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **Freeze** layers 4 · percent Chance To Freeze 1 · lasts 4.5s
>         - **Damage** can't damage White, Purple
>       - **Damage** can't damage White, Purple
>   - **Weapon (Lightning)** cooldown 2.3s
>     - **Projectile (LightningProj)** max pierce 5 · pierce 5
>       - **Damage** damage 3 · can't damage Purple
>       - **Lightning** splits 2 · split Range 86 · delay 0.05
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
> - **Attack (TornadoAttack)** camo ✓
>   - **Weapon (Tornado)** cooldown 2.5s
>     - **Projectile** pierce 60
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (Projectile)** tag Ddt
>       - **FilterOutTag (Projectile) #2** tag Moabs
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Damage** can't damage White, Purple
>       - **Travel** speed 72 · lasts 1.042s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (Projectile)** tag Ddt
>         - **FilterOutTag (Projectile) #2** tag Moabs
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Wind** distance Min 150 · distance Max 250 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 160
>     - **FilterOutTag** tag Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Monarch of Storms**
**$60,000** · E $51,000 · H $64,800 · I $72,000
Total $67,800 · XP to unlock 35,000
*Calls forth a relentless barrage of superstorms. Blasts all Bloon types for massive damage and blows them away from the exit.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon (BallLightning) › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › Damage**: damage 3 → damage 10
- new **Attack › Weapon (SuperstormTornado)**: cooldown 4s
- new **Attack › Weapon (SuperstormTornado) › Projectile**: pierce 200
- new **Attack › Weapon (SuperstormTornado) › Projectile › FilterOutTag**: tag Boss
- new **Attack › Weapon (SuperstormTornado) › Projectile › Damage**: damage 100
- new **Attack › Weapon (SuperstormTornado) › Projectile › Travel**: speed 35 · lasts 12.86s
- new **Attack › Weapon (SuperstormTornado) › Projectile › Filter › FilterOutTag**: tag Boss
- new **Attack › Weapon (SuperstormTornado) › Projectile › Wind**: distance Min 100 · distance Max 400 · chance 1 · affect Moab yes · distance Scale For Tags 0.5 · distance Scale For Tags Tags Zomg · distance Scale For Tags Tags List Zomg · speed Multiplier 2
- new **Attack › Weapon (SuperstormTornado) › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
- new **Attack › Weapon (SuperstormTornado) › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **Attack › Weapon (SuperstormTornado) › Projectile › CollideExtraPierceReduction (Moab)**: bloon Tag Moab · extra Amount 2
- new **Attack › Weapon (SuperstormTornado) › Projectile › CollideExtraPierceReduction (Bfb)**: bloon Tag Bfb · extra Amount 8
- new **Attack › Weapon (SuperstormTornado) › Projectile › CollideExtraPierceReduction (Ddt)**: bloon Tag Ddt · extra Amount 6
- new **Attack › Weapon (SuperstormTornado) › Projectile › CollideExtraPierceReduction (Zomg)**: bloon Tag Zomg · extra Amount 32
- new **Attack › Weapon (SuperstormTornado) › Projectile › RemoveBloonModifiers**: cleanse Only If Damaged yes
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile)**: pierce ∞
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › FilterBloonIfDamageType (FilterWhiteIfDamageType)**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › FilterBloonIfDamageType (FilterPurpleIfDamageType)**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Travel**: speed 24 · lasts 3.75s
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Filter › FilterBloonIfDamageType (FilterWhiteIfDamageType)**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Filter › FilterBloonIfDamageType (FilterPurpleIfDamageType)**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › CreateProjectileOnInterval**: only If Has Target yes · range 43 · target Type Random
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj)**: max pierce 5 · pierce 5
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › Damage**: damage 10 · can't damage Purple
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › Lightning**: splits 2 · split Range 43 · delay 0.05
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › CreateProjectileOnInterval › Projectile (BallLightningProj) › RemoveBloonModifiers**: cleanse Only If Damaged yes
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Freeze**: layers 4 · percent Chance To Freeze 1 · lasts 4.5s
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Freeze › Damage**: can't damage White, Purple
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Projectile (SpawningProjectile) › Damage**: can't damage White, Purple
- new **Attack › Weapon (SuperstormTornado) › Projectile › CreateProjectileOnInterval › Emission**: spread 120° · count 1
- new **Attack › Weapon (SuperstormTornado) › Projectile › ClearHitBloons**: every 1
- **Attack › Weapon (Lightning) › Projectile (LightningProj) › Damage**: damage 3 → damage 30

> [!abstract]- Full stats at 500
> - **Tower** range 35
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 2
>       - **Damage** damage 1
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>     - **Offset** range 45
>   - **Weapon (BallLightning)** cooldown 6s
>     - **Projectile (SpawningProjectile)** pierce ∞
>       - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>       - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>       - **Travel** speed 24 · lasts 3.75s
>         - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>         - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>       - **CreateProjectileOnInterval** only If Has Target yes · range 43 · target Type Random
>         - **Projectile (BallLightningProj)** max pierce 5 · pierce 5
>           - **Damage** damage 10 · can't damage Purple
>           - **Lightning** splits 2 · split Range 43 · delay 0.05
>           - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **Freeze** layers 4 · percent Chance To Freeze 1 · lasts 4.5s
>         - **Damage** can't damage White, Purple
>       - **Damage** can't damage White, Purple
>   - **Weapon (SuperstormTornado)** cooldown 4s
>     - **Projectile** pierce 200
>       - **FilterOutTag** tag Boss
>       - **Damage** damage 100
>       - **Travel** speed 35 · lasts 12.86s
>         - **FilterOutTag** tag Boss
>       - **Wind** distance Min 100 · distance Max 400 · chance 1 · affect Moab yes · distance Scale For Tags 0.5 · distance Scale For Tags Tags Zomg · distance Scale For Tags Tags List Zomg · speed Multiplier 2
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **CollideExtraPierceReduction (Moab)** bloon Tag Moab · extra Amount 2
>       - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 8
>       - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 6
>       - **CollideExtraPierceReduction (Zomg)** bloon Tag Zomg · extra Amount 32
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>         - **Projectile (SpawningProjectile)** pierce ∞
>           - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>           - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>           - **Travel** speed 24 · lasts 3.75s
>             - **FilterBloonIfDamageType (FilterWhiteIfDamageType)** if Cant Hit Bloon Properties 4
>             - **FilterBloonIfDamageType (FilterPurpleIfDamageType)** if Cant Hit Bloon Properties 8
>           - **CreateProjectileOnInterval** only If Has Target yes · range 43 · target Type Random
>             - **Projectile (BallLightningProj)** max pierce 5 · pierce 5
>               - **Damage** damage 10 · can't damage Purple
>               - **Lightning** splits 2 · split Range 43 · delay 0.05
>               - **RemoveBloonModifiers** cleanse Only If Damaged yes
>           - **Freeze** layers 4 · percent Chance To Freeze 1 · lasts 4.5s
>             - **Damage** can't damage White, Purple
>           - **Damage** can't damage White, Purple
>         - **Emission** spread 120° · count 1
>       - **ClearHitBloons** every 1
>   - **Weapon (Lightning)** cooldown 2.3s
>     - **Projectile (LightningProj)** max pierce 5 · pierce 5
>       - **Damage** damage 30 · can't damage Purple
>       - **Lightning** splits 2 · split Range 86 · delay 0.05
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
> - **Attack (TornadoAttack)** camo ✓
>   - **Weapon (Tornado)** cooldown 2.5s
>     - **Projectile** pierce 60
>       - **FilterMutatedTarget** mutation Ids Wind
>       - **FilterOutTag (Projectile)** tag Ddt
>       - **FilterOutTag (Projectile) #2** tag Moabs
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Damage** can't damage White, Purple
>       - **Travel** speed 72 · lasts 1.042s
>         - **FilterMutatedTarget** mutation Ids Wind
>         - **FilterOutTag (Projectile)** tag Ddt
>         - **FilterOutTag (Projectile) #2** tag Moabs
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 12
>       - **Wind** distance Min 150 · distance Max 250 · chance 1 · speed Multiplier 1
>       - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot · keys Glue, SolverDot, LiquifierDot, DissolverDot, CorrosiveDot
>       - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 160
>     - **FilterOutTag** tag Moabs
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Thorn Swarm**
**$250** · E $215 · H $270 · I $300
Total $650 · XP to unlock 140
*Shoots 8 thorns per shot instead of 5.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon › Emission**: count 5 → count 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Heart of Oak**
**$350** · E $300 · H $380 · I $420
Total $1,000 · XP to unlock 600
*Attacks convert Regrow Bloons into normal Bloons. Gains 1% pierce for every life gained from the starting value after the upgrade. Maxes at 100% and diminishes if lives are lost.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon › Projectile (BaseProjectile) › RemoveBloonModifiers**: cleanse Regen yes
- new **Attack › Weapon › PierceFromLivesGained**: pierce Percent Per Life 0.01 · life Cap 100
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Druid of the Jungle**
**$1,050** · E $895 · H $1,135 · I $1,260
Total $2,050 · XP to unlock 2,000
*Calls a vine from the ground to entangle and crush Bloons one at a time, leaving behind a deadly thorn pile.*
%% col-break:68 %%
**Changes** (030)
- new **Attack (JungleVine)**: camo ✗ · range ∞ · attack Through Walls yes
- new **Attack (JungleVine) › Weapon**: cooldown 2.6s
- new **Attack (JungleVine) › Weapon › Projectile (Collidable)**: pierce ∞
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › FilterOutTag**: tag Moabs
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › Filter › FilterOutTag**: tag Moabs
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › Damage**: damage ∞ · can't damage Lead, Frozen
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › Lifetime**: lasts 0.1s
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile**: pierce 20
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › Lifetime**: lasts 4.5s
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › RefreshPierce**: every 0.3 · is Buffed By Rate yes
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › ClearHitBloons**: every 0.3
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › FadeProjectile**: start Fading At 4
- new **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › RemoveBloonModifiers**: cleanse Regen yes
- new **Attack (JungleVine) › Weapon › JungleVineLimitProjectile**: limit 1
- new **Attack (JungleVine) › Weapon › PierceFromLivesGained**: pierce Percent Per Life 0.01 · life Cap 40
- new **Attack (JungleVine) › Filter › FilterOutOffscreen**: include Bloon Radius yes
- new **Attack (JungleVine) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 17
- new **Attack (JungleVine) › Filter › FilterBloonIfDamageType › Damage**: damage ∞ · can't damage Lead, Frozen
- new **Attack (JungleVine) › Filter › FilterWithTags**: inclusive yes

> [!abstract]- Full stats at 030
> - **Tower** range 35
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 8 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Only If Damaged yes
>     - **Offset** range 45
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 100
> - **Attack (JungleVine)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2.6s
>     - **Projectile (Collidable)** pierce ∞
>       - **FilterOutTag** tag Moabs
>         - **FilterOutTag** tag Moabs
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>       - **Lifetime** lasts 0.1s
>         - **Projectile** pierce 20
>           - **Lifetime** lasts 4.5s
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **RefreshPierce** every 0.3 · is Buffed By Rate yes
>           - **ClearHitBloons** every 0.3
>           - **FadeProjectile** start Fading At 4
>           - **RemoveBloonModifiers** cleanse Regen yes
>     - **JungleVineLimitProjectile** limit 1
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 40
>     - **FilterOutOffscreen** include Bloon Radius yes
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 17
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>     - **FilterWithTags** inclusive yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Jungle's Bounty**
**$4,900** · E $4,165 · H $5,290 · I $5,880
Total $6,950 · XP to unlock 11,000
*Vines create stronger thorn piles. Druid generates cash and lives at the end of each round, plus extra cash per Banana Farm near the Druid. Vine Crush Ability: Vines grab many Bloons at once, following Druid's target priority.*
%% col-break:68 %%
**Changes** (040)
- **Tower**: range 35 → range 45
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile**: pierce 20 → pierce 30
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › Lifetime**: lasts 4.5s → lasts 9s
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › Damage**: damage 1 → damage 2
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › RefreshPierce**: every 0.3 → every 0.2
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › ClearHitBloons**: every 0.3 → every 0.2
- new **Ability (Jungle's Bounty)**: activate On Round End yes
- new **Ability (Jungle's Bounty) › CashPerTowerInRange**: tower Ids BananaFarm, DruidParagonTree · base Cash 120 · extra Cash Per Tier 10, 20, 40, 60, 120, 120 · max Cash Generation 10000 · text Lifespan 1
- new **Ability (Jungle's Bounty) › BonusLivesOnAbility**: amount 1
- new **Ability (Vine Crush)**: cooldown 30s
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine)**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon**: cooldown 99999s
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › MultiInstantEmission**: amount 10
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile**: pierce ∞
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › FilterOutTag**: tag Moabs
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › Filter › FilterOutTag**: tag Moabs
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › Damage**: damage ∞ · can't damage Lead, Frozen
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › Lifetime**: lasts 0.1s
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › JungleVineLimitProjectile**: limit 10
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › PierceFromLivesGained**: pierce Percent Per Life 0.01 · life Cap 40
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Filter › FilterOutOffscreen**: include Bloon Radius yes
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 17
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Filter › FilterBloonIfDamageType › Damage**: damage ∞ · can't damage Lead, Frozen
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Filter › FilterWithTags**: inclusive yes

> [!abstract]- Full stats at 040
> - **Tower** range 45
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 8 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Only If Damaged yes
>     - **Offset** range 45
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 100
> - **Attack (JungleVine)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2.6s
>     - **Projectile (Collidable)** pierce ∞
>       - **FilterOutTag** tag Moabs
>         - **FilterOutTag** tag Moabs
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>       - **Lifetime** lasts 0.1s
>         - **Projectile** pierce 30
>           - **Lifetime** lasts 9s
>           - **Damage** damage 2 · can't damage Lead, Frozen
>           - **RefreshPierce** every 0.2 · is Buffed By Rate yes
>           - **ClearHitBloons** every 0.2
>           - **FadeProjectile** start Fading At 4
>           - **RemoveBloonModifiers** cleanse Regen yes
>     - **JungleVineLimitProjectile** limit 1
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 40
>     - **FilterOutOffscreen** include Bloon Radius yes
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 17
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>     - **FilterWithTags** inclusive yes
> - **Ability (Jungle's Bounty)** activate On Round End yes
>   - **CashPerTowerInRange** tower Ids BananaFarm, DruidParagonTree · base Cash 120 · extra Cash Per Tier 10, 20, 40, 60, 120, 120 · max Cash Generation 10000 · text Lifespan 1
>   - **BonusLivesOnAbility** amount 1
> - **Ability (Vine Crush)** cooldown 30s
>     - **Attack (JungleVine)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **MultiInstantEmission** amount 10
>         - **Projectile** pierce ∞
>           - **FilterOutTag** tag Moabs
>             - **FilterOutTag** tag Moabs
>           - **Damage** damage ∞ · can't damage Lead, Frozen
>           - **Lifetime** lasts 0.1s
>         - **JungleVineLimitProjectile** limit 10
>         - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 40
>         - **FilterOutOffscreen** include Bloon Radius yes
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 17
>           - **Damage** damage ∞ · can't damage Lead, Frozen
>         - **FilterWithTags** inclusive yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Spirit of the Forest**
**$35,000** · E $29,750 · H $37,800 · I $42,000
Total $41,950 · XP to unlock 40,000
*Grows thorned vines along the path that deal constant damage and bonus damage to ceramics. Vines nearest the Spirit of the Forest do more damage. Activated ability grabs more Bloons.*
%% col-break:68 %%
**Changes** (050)
- new **PerRoundCashBonusTower**: cash Per Round 1000 · lasts 1s
- new **SpiritOfTheForest**: objects To Place Far ca0d7525455bad4419a64d548f02d40f, 66fac218aac221a4e842c696e6542a51, 28a99e771f710e14ca55fdf0e2b44696, ca0d7525455bad4419a64d548f02d40f · objects To Place Middle 0116eef9af1e0f7499aedffa24fa3e35, ca83da3d54e98764cb7dc2961fb7b69d, a7e0d93244f155642aacbfa128d92704, 0116eef9af1e0f7499aedffa24fa3e35 · objects To Place Close 59776fd9878ddec43a68a870ca6e4bf7, b356d24f17288b147948e21dca7012c2, 40ac80c0c7356814095bf2f272b17889, 59776fd9878ddec43a68a870ca6e4bf7 · middle Range 100 · close Range 50 · spacing Min 12 · spacing Max 15 · scale Min 0.8 · scale Max 1.2 · rotation Min 145 · rotation Max 210 · offset Max 1 · circle Radius 360 · generate Radius 6 · time 120 · amount Per Frame 0.05 · max Scale 1 · scale Time 0.5 · max Scale Vector3 1 · spirit Of The Forest Model 38 1 · spirit Of The Forest Model 39 1
- new **SpiritOfTheForest › DamageOverTimeZone**: only Affect Onscreen yes
- new **SpiritOfTheForest › DamageOverTimeZone › DamageOverTimeCustom**: damage 1 · can't damage Lead, Frozen · every 0.5 · trigger Immediate yes · bloon Tags List Ceramic, Moabs · multiplier 1 · additive 14
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 6
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › Damage**: damage 2 → damage 5
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › RefreshPierce**: every 0.2 → every 0.1
- **Attack (JungleVine) › Weapon › Projectile (Collidable) › On hit › Projectile › ClearHitBloons**: every 0.2 → every 0.1
- **Ability (Jungle's Bounty) › BonusLivesOnAbility**: amount 1 → amount 25
- **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › MultiInstantEmission**: amount 10 → amount 20
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile**: pierce 30
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › Lifetime**: lasts 9s
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › Damage**: damage 5 · can't damage Lead, Frozen
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › RefreshPierce**: every 0.1 · is Buffed By Rate yes
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › ClearHitBloons**: every 0.1
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › FadeProjectile**: start Fading At 4
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › Projectile › On hit › Projectile › RemoveBloonModifiers**: cleanse Regen yes
- **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Weapon › JungleVineLimitProjectile**: limit 10 → limit 20
- new **Ability (Vine Crush) › Activates attack › Attack (JungleVine) › Filter › FilterOutOffscreen #2**: include Bloon Radius yes

> [!abstract]- Full stats at 050
> - **Tower** range 45
> - **PerRoundCashBonusTower** cash Per Round 1000 · lasts 1s
> - **SpiritOfTheForest** objects To Place Far ca0d7525455bad4419a64d548f02d40f, 66fac218aac221a4e842c696e6542a51, 28a99e771f710e14ca55fdf0e2b44696, ca0d7525455bad4419a64d548f02d40f · objects To Place Middle 0116eef9af1e0f7499aedffa24fa3e35, ca83da3d54e98764cb7dc2961fb7b69d, a7e0d93244f155642aacbfa128d92704, 0116eef9af1e0f7499aedffa24fa3e35 · objects To Place Close 59776fd9878ddec43a68a870ca6e4bf7, b356d24f17288b147948e21dca7012c2, 40ac80c0c7356814095bf2f272b17889, 59776fd9878ddec43a68a870ca6e4bf7 · middle Range 100 · close Range 50 · spacing Min 12 · spacing Max 15 · scale Min 0.8 · scale Max 1.2 · rotation Min 145 · rotation Max 210 · offset Max 1 · circle Radius 360 · generate Radius 6 · time 120 · amount Per Frame 0.05 · max Scale 1 · scale Time 0.5 · max Scale Vector3 1 · spirit Of The Forest Model 38 1 · spirit Of The Forest Model 39 1
>   - **DamageOverTimeZone** only Affect Onscreen yes
>     - **DamageOverTimeCustom** damage 1 · can't damage Lead, Frozen · every 0.5 · trigger Immediate yes · bloon Tags List Ceramic, Moabs · multiplier 1 · additive 14
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 8 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 6 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.3s
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Only If Damaged yes
>     - **Offset** range 45
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 100
> - **Attack (JungleVine)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2.6s
>     - **Projectile (Collidable)** pierce ∞
>       - **FilterOutTag** tag Moabs
>         - **FilterOutTag** tag Moabs
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>       - **Lifetime** lasts 0.1s
>         - **Projectile** pierce 30
>           - **Lifetime** lasts 9s
>           - **Damage** damage 5 · can't damage Lead, Frozen
>           - **RefreshPierce** every 0.1 · is Buffed By Rate yes
>           - **ClearHitBloons** every 0.1
>           - **FadeProjectile** start Fading At 4
>           - **RemoveBloonModifiers** cleanse Regen yes
>     - **JungleVineLimitProjectile** limit 1
>     - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 40
>     - **FilterOutOffscreen** include Bloon Radius yes
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 17
>       - **Damage** damage ∞ · can't damage Lead, Frozen
>     - **FilterWithTags** inclusive yes
> - **Ability (Jungle's Bounty)** activate On Round End yes
>   - **CashPerTowerInRange** tower Ids BananaFarm, DruidParagonTree · base Cash 120 · extra Cash Per Tier 10, 20, 40, 60, 120, 120 · max Cash Generation 10000 · text Lifespan 1
>   - **BonusLivesOnAbility** amount 25
> - **Ability (Vine Crush)** cooldown 30s
>     - **Attack (JungleVine)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **MultiInstantEmission** amount 20
>         - **Projectile** pierce ∞
>           - **FilterOutTag** tag Moabs
>             - **FilterOutTag** tag Moabs
>           - **Damage** damage ∞ · can't damage Lead, Frozen
>           - **Lifetime** lasts 0.1s
>             - **Projectile** pierce 30
>               - **Lifetime** lasts 9s
>               - **Damage** damage 5 · can't damage Lead, Frozen
>               - **RefreshPierce** every 0.1 · is Buffed By Rate yes
>               - **ClearHitBloons** every 0.1
>               - **FadeProjectile** start Fading At 4
>               - **RemoveBloonModifiers** cleanse Regen yes
>         - **JungleVineLimitProjectile** limit 20
>         - **PierceFromLivesGained** pierce Percent Per Life 0.01 · life Cap 40
>         - **FilterOutOffscreen** include Bloon Radius yes
>         - **FilterOutOffscreen #2** include Bloon Radius yes
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 17
>           - **Damage** damage ∞ · can't damage Lead, Frozen
>         - **FilterWithTags** inclusive yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Druidic Reach**
**$100** · E $85 · H $110 · I $120
Total $500 · XP to unlock 120
*Increases range by a large amount.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 35 → range 45
- **Attack › Weapon › Projectile (BaseProjectile) › Travel**: lasts 0.3s → lasts 0.4s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Heart of Vengeance**
**$300** · E $255 · H $325 · I $360
Total $800 · XP to unlock 550
*Gains 10% attack speed and 1% for every life lost from the starting value after the upgrade. Maxes at 50% and diminishes if lives are restored.*
%% col-break:68 %%
**Changes** (002)
- new **Attack › Weapon › LifeBasedAttackSpeed**: rate Per Life 0.01 · life Cap 40 · base Rate Increase 0.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Druid of Wrath**
**$600** · E $510 · H $650 · I $720
Total $1,400 · XP to unlock 1,700
*Gains attack speed during the round as long as the Druid is attacking Bloons.*
%% col-break:68 %%
**Changes** (003)
- new **DamageBasedAttackSpeed**: damage Threshold 10 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120

> [!abstract]- Full stats at 003
> - **Tower** range 45
> - **DamageBasedAttackSpeed** damage Threshold 10 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.4s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>     - **Offset** range 45
>     - **LifeBasedAttackSpeed** rate Per Life 0.01 · life Cap 40 · base Rate Increase 0.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Poplust**
**$2,350** · E $2,000 · H $2,540 · I $2,820
Total $3,750 · XP to unlock 14,000
*Boosts attack speed and pierce for other Druids in the radius. Can stack up to 5 times on any single Druid.*
%% col-break:68 %%
**Changes** (004)
- new **PoplustSupport**: max Stack Size 5 · max Stacks 5 · rate Percent Increase 0.15 · pierce Percent Increase 0.15

> [!abstract]- Full stats at 004
> - **Tower** range 45
> - **PoplustSupport** max Stack Size 5 · max Stacks 5 · rate Percent Increase 0.15 · pierce Percent Increase 0.15
> - **DamageBasedAttackSpeed** damage Threshold 10 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.1s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.4s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>     - **Offset** range 45
>     - **LifeBasedAttackSpeed** rate Per Life 0.01 · life Cap 40 · base Rate Increase 0.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Avatar of Wrath**
**$45,000** · E $38,250 · H $48,600 · I $54,000
Total $48,750 · XP to unlock 33,000
*The more Bloons there are, the more damage it does!*
%% col-break:68 %%
**Changes** (005)
- **Tower**: range 45 → range 50
- **Attack › Weapon**: cooldown 1.1s → cooldown 0.55s
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 4
- **Attack › Weapon › Projectile (BaseProjectile) › Travel**: lasts 0.4s → lasts 0.8s
- new **Attack › Weapon › Projectile (BaseProjectile) › DamageModifierWrath**: rbe Threshold 3000 · damage 1 · max Damage Boost 30

> [!abstract]- Full stats at 005
> - **Tower** range 50
> - **PoplustSupport** max Stack Size 5 · max Stacks 5 · rate Percent Increase 0.15 · pierce Percent Increase 0.15
> - **DamageBasedAttackSpeed** damage Threshold 10 · increase Per Threshold 0.05 · max Stacks 20 · max Time In Frames Without Damage 120
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.55s
>     - **Emission** spread 25° · count 5 · start Offset 4
>     - **Projectile (BaseProjectile)** pierce 1
>       - **Damage** damage 4 · can't damage Lead, Frozen
>       - **Travel** speed 340 · lasts 0.8s
>       - **RemoveBloonModifiers** cleanse Only If Damaged yes
>       - **DamageModifierWrath** rbe Threshold 3000 · damage 1 · max Damage Boost 30
>     - **Offset** range 45
>     - **LifeBasedAttackSpeed** rate Per Life 0.01 · life Cap 40 · base Rate Increase 0.1
%% col-end %%

## Paragon

**Root of all Nature** · **$475,000** · E $403,750 · H $513,000 · I $570,000
*That from which all life branches.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 50
> - **IncreaseAttackSpeedWhileAttacking** max Time Without Attacking 0.51 · increase Per Attack 0.05 · max Stacks 20 · max Time In Frames Without Attacking 30
> - **SpiritOfTheForest** objects To Place Far f5bc4ccc4e2dd904781bf69c7d7b95f2, 915b1a14c924b6b4085f50961ab4dc23, 6ca47313faba44a4dbee41cfb8d9b383, f5bc4ccc4e2dd904781bf69c7d7b95f2 · objects To Place Middle abd2a5f14ed8e5f419151c5626b9a0b9, 18f9c6e698956334b8c4aabee856e8da, 1812610ab02ce0f46820ef6f6dc7d78c, abd2a5f14ed8e5f419151c5626b9a0b9 · objects To Place Close 6a121796e7ae4c14dbbb302545b20337, 61778009e11d59344a268aa4f1842689, dc1b5994a9383c84d8ce6e1af17c31bd, 6a121796e7ae4c14dbbb302545b20337 · middle Range 100 · close Range 50 · spacing Min 12 · spacing Max 15 · scale Min 0.8 · scale Max 1.2 · rotation Min 145 · rotation Max 210 · offset Max 1 · circle Radius 360 · generate Radius 6 · time 120 · amount Per Frame 0.05 · max Scale 1 · scale Time 0.5 · max Scale Vector3 1 · spirit Of The Forest Model 38 1 · spirit Of The Forest Model 39 1
>   - **DamageOverTimeZone** only Affect Onscreen yes
>     - **DamageOverTimeCustom** damage 30 · every 0.5 · trigger Immediate yes · bloon Tags List Ceramic, Moabs · multiplier 1 · additive 300
>       - **DamageModifierForCashAmount (TrackForestZoneFar)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneFar) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneFar) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneMiddle)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneMiddle) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneMiddle) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneClose)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneClose) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (TrackForestZoneClose) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
> - **ParagonAssetSwapPerDegree (Druid-Paragon)** display Degrees f66b5b2f239ef054e977dc3dc9db637f, f66b5b2f239ef054e977dc3dc9db637f, 6d4c5de4d0da3a34b91fc972a021bd57, 09bf14de47c13894fa840e4f7ba036d1, 45f803e83f597cd4ab60ce395ed5c616
> - **ParagonAssetSwapPerDegree (Druid-Paragon) #2** display Degrees e616bec83d2fbcc48bb7dcd59ef6cabd, e616bec83d2fbcc48bb7dcd59ef6cabd, e616bec83d2fbcc48bb7dcd59ef6cabd, 2b22007102f3aba42adae70a6bf46666, 2b22007102f3aba42adae70a6bf46666
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.5s
>     - **Emission** count 7
>     - **Projectile (BaseProjectile)** pierce 3
>       - **Damage** damage 70
>       - **Travel** speed 300 · lasts 0.6667s
>       - **Bonus damage (Boss)** +130 damage vs Boss · must Include All Tags yes · apply Over Max Damage yes
>       - **Bounces to new target** distance 60 · max Bounces ∞ · delay 0.05
>       - **DamageModifierForCashAmount (BaseProjectile)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (BaseProjectile) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (BaseProjectile) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
>       - **DamageModifierPrimordialWrath** rbe Threshold 30000 · damage Multiplier 0.5 · max Damage Multiplier 5 · extra Rbe Per Boss Skull 50000
>       - **Bonus damage (Grow)** +70 damage vs Grow · apply Over Max Damage yes
>     - **Offset** range 25
> - **ObynBuff** wall Of Trees Capacity Mult 3 · wall Of Trees Cooldown Mult 0.35 · totem Spawn Radius Mult 2 · totem Spawn Cooldown Mult 0.35 · main Attack Damage Mult 11 · bramble Damage Mult 11
>   - **Bonus damage** damage Multiplier 11
> - **Ability (Jungle's Bounty)** activate On Round End yes
>   - **CashPerTowerInRange** tower Ids BananaFarm, DruidParagonTree · base Cash 240 · extra Cash Per Tier 20, 40, 60, 80, 240, 480 · range Increase ∞ · max Cash Generation 10000 · text Lifespan 1 · bad Pop Multiplier 0.5 · boss Skull Multiplier 2.5
>   - **BonusLivesOnAbility** amount 1
> - **Attack (Spawner)** camo ✓ · range 150 · attack Through Walls yes
>   - **Weapon** cooldown 10s
>     - **Projectile** pierce 1
>       - **CreateTower** position At Target yes · use Parent Target Priority yes
>         - **Tower (Tree)** tower Tree
>       - **Lifetime** lasts 5s
>   - **RandomPosition** min Distance 8 · max Distance 150 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 36
> - **Ability (Primordial Wrath)** cooldown 9s
>   - **PrimordialWrath** end Animation State 3 · cash Per Second Min 1000 · cash Per Second Max 10000 · depletion Percent 1 · range Multiplier 1.35 · attack Spread Multiplier 0.2 · buff Rbe Threshold 30000 · extra Rbe Per Boss Skull 50000 · damage Multiplier Per Threshold 0.5 · max Multiplier 5 · tree Subtower Id DruidParagonTree · cash Gen Buff Icon Name BuffIconRootOfAllNatureBananaFarm · cash Gen Buff Locs Name BuffIconRootOfAllNatureBananaFarm · depletion As Multiplier 0.01
>     - **Projectile (BaseProjectile)** pierce 3
>       - **Damage** damage 70
>       - **Travel** speed 300 · lasts 0.6667s
>       - **Bonus damage (Boss)** +130 damage vs Boss · must Include All Tags yes · apply Over Max Damage yes
>       - **Bounces to new target** distance 60 · max Bounces ∞ · delay 0.05
>       - **DamageModifierForCashAmount (BaseProjectile)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (BaseProjectile) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (BaseProjectile) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
>       - **DamageModifierPrimordialWrath** rbe Threshold 30000 · damage Multiplier 0.5 · max Damage Multiplier 5 · extra Rbe Per Boss Skull 50000
>       - **Bonus damage (Grow)** +70 damage vs Grow · apply Over Max Damage yes
>     - **Projectile** pierce 20
>       - **Damage** damage 20
>       - **Bonus damage (Boss)** +80 damage vs Boss · must Include All Tags yes · apply Over Max Damage yes
>       - **Travel** speed 35 · lasts 2.857s
>       - **CollideExtraPierceReduction** bloon Tag Moab · extra Amount 4
>       - **CollideExtraPierceReduction #2** bloon Tag Bfb · extra Amount 7
>       - **CollideExtraPierceReduction #3** bloon Tag Ddt · extra Amount 5
>       - **CollideExtraPierceReduction #4** bloon Tag Zomg · extra Amount 19
>       - **Wind** distance Min 50 · distance Max 150 · chance 1 · affect Moab yes · speed Multiplier 2
>       - **DamageModifierForCashAmount (Projectile)** damage Multiplier 1.25 · cash Threshold 1000000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (Projectile) #2** damage Multiplier 1.5 · cash Threshold 2500000 · stack Id druid_paragon
>       - **DamageModifierForCashAmount (Projectile) #3** damage Multiplier 2 · cash Threshold 5000000 · stack Id druid_paragon
> - **AddBehaviorToBloonInZone** zone Radius ∞
>   - **FilterWithTag** tag Grow
