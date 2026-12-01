---
tags:
  - btd6/tower
  - btd6/tower/primary
category: "Primary"
cost: 400
cost_hard: 430
range: 20
damage: 1
cooldown: 2.4
camo: false
cant_damage:
  - Lead
  - White
path_1:
  - Permafrost
  - Cold Snap
  - Ice Shards
  - Embrittlement
  - Super Brittle
path_2:
  - Enhanced Freeze
  - Deep Freeze
  - Arctic Wind
  - Snowstorm
  - Absolute Zero
path_3:
  - Larger Radius
  - Re-Freeze
  - Cryo Cannon
  - Icicles
  - Icicle Impale
paragon: "Herald of Everfrost"
---

# Ice Monkey

[[Bloons TD 6]] › [[Towers]] · **Primary** · game data v57.4

> [!summary] At a glance
> *Pops and freezes nearby Bloons for a short time. Frozen Bloons are immune to sharp damage. Can't freeze White, Zebra or Lead Bloons. Can be placed on land and water.*
> **Cost** **$400** · E $340 · H $430 · I $480 ([[Costs and XP|difficulty prices]])
> **Placed on** land, water · **Range** 20 · **Damage** 1 · **Pierce** — · **Cooldown** 2.4s · **Camo** ✗ · **Can't damage** Lead, White ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 20
- **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
  - **Projectile (BaseProjectile)** pierce 40
    - **FilterOutTag** tag Moabs
    - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
    - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
    - **Lifetime** lasts 0.05s
      - **FilterOutTag** tag Moabs
      - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
      - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
    - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
      - **Damage** damage 1 · max damage -1 · can't damage Lead, White
    - **Damage** damage 1 · max damage -1 · can't damage Lead, White
    - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
- **FreezeNearbyWater** area Height Offset 1
- **Attack** camo ✗
  - **Weapon** cooldown 2.4s
    - **Projectile (BaseProjectile)** pierce 40
      - **FilterOutTag** tag Moabs
      - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
      - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
      - **Lifetime** lasts 0.05s
        - **FilterOutTag** tag Moabs
        - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
        - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
      - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
        - **Damage** damage 1 · max damage -1 · can't damage Lead, White
      - **Damage** damage 1 · max damage -1 · can't damage Lead, White
      - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
    - **FilterOutTag** tag Moabs
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Permafrost $150 → Cold Snap $350 → Ice Shards $1,500 → Embrittlement $2,300 → Super Brittle $28,000
  total for 500: $32,700
- **Path 2** Enhanced Freeze $200 → Deep Freeze $300 → Arctic Wind $2,750 → Snowstorm $4,750 → Absolute Zero $21,000
  total for 050: $29,400
- **Path 3** Larger Radius $150 → Re-Freeze $200 → Cryo Cannon $1,900 → Icicles $2,750 → Icicle Impale $30,000
  total for 005: $35,400
- **Paragon** [[#Paragon|Herald of Everfrost]] $300,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Permafrost**
**$150** · E $130 · H $160 · I $180
Total $550 · XP to unlock 160
*Bloons move slowly even after thawing out.*
%% col-break:68 %%
**Changes** (100)
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Slow**: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
- new **Attack › Weapon › Projectile (BaseProjectile) › Slow**: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Cold Snap**
**$350** · E $300 · H $380 · I $420
Total $900 · XP to unlock 500
*Can freeze and pop Lead and Camo Bloons.*
%% col-break:68 %%
**Changes** (200)
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze › Damage**: can't damage Lead, White → can't damage White
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Damage**: can't damage Lead, White → can't damage White
- **Attack**: camo ✗ → camo ✓
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze › Damage**: can't damage Lead, White → can't damage White
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: can't damage Lead, White → can't damage White
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterBloonIfDamageType**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterBloonIfDamageType**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Ice Shards**
**$1,500** · E $1,275 · H $1,620 · I $1,800
Total $2,400 · XP to unlock 2,500
*Removes Camo and Regrow properties when damaging Bloons. Razor sharp shards fly out when Frozen Bloons pop.*
%% col-break:68 %%
**Changes** (300)
- **Tower**: range 20 → range 25
- **LinkProjectileRadiusToTowerRange**: base Tower Range 20 → base Tower Range 25
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon**: layers 2 · lasts 1.5s
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop**: pierce Override -1 · ignore Same Frame Degrade yes
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard)**: max pierce 3 · pierce 3
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Damage**: damage 2 · max damage -1 · can't damage Lead
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Travel**: speed 250 · lasts 0.08s
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Emission**: spread 360° · count 3
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: layers 2 · lasts 1.5s
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop**: pierce Override -1 · ignore Same Frame Degrade yes
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard)**: max pierce 3 · pierce 3
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Damage**: damage 2 · max damage -1 · can't damage Lead
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Travel**: speed 250 · lasts 0.08s
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Emission**: spread 360° · count 3
- new **Attack › Weapon › Projectile (BaseProjectile) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FreezeModifierForTags**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FreezeModifierForTags**

> [!abstract]- Full stats at 300
> - **Tower** range 25
> - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 40
>     - **FilterOutTag** tag Moabs
>     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>     - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
>     - **Lifetime** lasts 0.05s
>     - **Damage** damage 1 · max damage -1 · can't damage White
>     - **Applies to bloon** layers 2 · lasts 1.5s
>       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>         - **Projectile (Shard)** max pierce 3 · pierce 3
>           - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Travel** speed 250 · lasts 0.08s
>         - **Emission** spread 360° · count 3
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>       - **Damage** damage 1 · max damage -1 · can't damage White
>     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✓
>   - **Weapon** cooldown 2.4s
>     - **Projectile (BaseProjectile)** pierce 40
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
>       - **Lifetime** lasts 0.05s
>       - **Damage** damage 1 · max damage -1 · can't damage White
>       - **Applies to bloon** layers 2 · lasts 1.5s
>         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>           - **Projectile (Shard)** max pierce 3 · pierce 3
>             - **Damage** damage 2 · max damage -1 · can't damage Lead
>             - **Travel** speed 250 · lasts 0.08s
>           - **Emission** spread 360° · count 3
>         - **FilterOutTag** tag Moabs
>         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>         - **Damage** damage 1 · max damage -1 · can't damage White
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>     - **FilterOutTag** tag Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Embrittlement**
**$2,300** · E $1,955 · H $2,485 · I $2,760
Total $4,700 · XP to unlock 8,250
*Can hit MOAB-class Bloons. All hit Bloons become brittle, taking extra damage while frozen, and losing Lead immunity for a short time.*
%% col-break:68 %%
**Changes** (400)
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Slow**: layers 2 → layers 3 · multiplier 0.5 → multiplier 1
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon**: layers 2 → layers 3
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › RemoveDamageTypeModifier**: lasts 2s · layers 3 · bloon Properties To Remove 17
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: layers 2 → layers 3
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon**: lasts 2s · per Hit Damage Addition 1 · layers 3
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon › FilterMutatedTarget**: mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › SlowModifierForTag (RegularBloonPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
- **Attack › Weapon › Projectile (BaseProjectile) › Slow**: layers 2 → layers 3 · multiplier 0.5 → multiplier 1
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: layers 2 → layers 3
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes
- new **Attack › Weapon › Projectile (BaseProjectile) › RemoveDamageTypeModifier**: lasts 2s · layers 3 · bloon Properties To Remove 17
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: layers 2 → layers 3
- new **Attack › Weapon › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon**: lasts 2s · per Hit Damage Addition 1 · layers 3
- new **Attack › Weapon › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon › FilterMutatedTarget**: mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
- new **Attack › Weapon › Projectile (BaseProjectile) › SlowModifierForTag (RegularBloonPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
- new **Attack › Weapon › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**
- removed **Attack › Filter › FilterOutTag**

> [!abstract]- Full stats at 400
> - **Tower** range 25
> - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 40
>     - **Slow** layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1
>     - **Lifetime** lasts 0.05s
>     - **Damage** damage 1 · max damage -1 · can't damage White
>     - **Applies to bloon** layers 3 · lasts 1.5s
>       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>         - **Projectile (Shard)** max pierce 3 · pierce 3
>           - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Travel** speed 250 · lasts 0.08s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **Emission** spread 360° · count 3
>     - **RemoveDamageTypeModifier** lasts 2s · layers 3 · bloon Properties To Remove 17
>     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>       - **Damage** damage 1 · max damage -1 · can't damage White
>     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>     - **AddBonusDamagePerHitToBloon** lasts 2s · per Hit Damage Addition 1 · layers 3
>       - **FilterMutatedTarget** mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
>     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✓
>   - **Weapon** cooldown 2.4s
>     - **Projectile (BaseProjectile)** pierce 40
>       - **Slow** layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1
>       - **Lifetime** lasts 0.05s
>       - **Damage** damage 1 · max damage -1 · can't damage White
>       - **Applies to bloon** layers 3 · lasts 1.5s
>         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>           - **Projectile (Shard)** max pierce 3 · pierce 3
>             - **Damage** damage 2 · max damage -1 · can't damage Lead
>             - **Travel** speed 250 · lasts 0.08s
>             - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>           - **Emission** spread 360° · count 3
>       - **RemoveDamageTypeModifier** lasts 2s · layers 3 · bloon Properties To Remove 17
>       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>         - **Damage** damage 1 · max damage -1 · can't damage White
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>       - **AddBonusDamagePerHitToBloon** lasts 2s · per Hit Damage Addition 1 · layers 3
>         - **FilterMutatedTarget** mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
>       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Super Brittle**
**$28,000** · E $23,800 · H $30,240 · I $33,600
Total $32,700 · XP to unlock 25,000
*Bloons take huge damage while frozen, while Ice Shards rip through Ceramic Bloons like paper!*
%% col-break:68 %%
**Changes** (500)
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Slow**: layers 3 → layers 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Damage**: damage 1 → damage 5 · ~~can't damage White~~
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon**: layers 3 → layers 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Damage**: damage 2 → damage 5
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Travel**: lasts 0.08s → lasts 0.16s
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Emission**: count 3 → count 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › RemoveDamageTypeModifier**: lasts 2s → lasts 3s · layers 3 → layers 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: layers 3 → layers 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze › Damage**: damage 1 → damage 5 · ~~can't damage White~~
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon**: lasts 2s → lasts 3s · per Hit Damage Addition 1 → per Hit Damage Addition 4 · layers 3 → layers 6
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon › FilterMutatedTarget**: mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle → mutation Ids Ice:Debuff:ParagonBrittle
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: ~~prevent Mutation yes~~
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › RemoveMutatorsFromBloon**: mutator Id List Ice:Debuff:Embrilttlement
- **Attack › Weapon**: cooldown 2.4s → cooldown 1.56s
- **Attack › Weapon › Projectile (BaseProjectile) › Slow**: layers 3 → layers 6
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 5 · ~~can't damage White~~
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: layers 3 → layers 6
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Damage**: damage 2 → damage 5
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Projectile (Shard) › Travel**: lasts 0.08s → lasts 0.16s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › EmitOnPop › Emission**: count 3 → count 6
- **Attack › Weapon › Projectile (BaseProjectile) › RemoveDamageTypeModifier**: lasts 2s → lasts 3s · layers 3 → layers 6
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: layers 3 → layers 6
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze › Damage**: damage 1 → damage 5 · ~~can't damage White~~
- **Attack › Weapon › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon**: lasts 2s → lasts 3s · per Hit Damage Addition 1 → per Hit Damage Addition 4 · layers 3 → layers 6
- **Attack › Weapon › Projectile (BaseProjectile) › AddBonusDamagePerHitToBloon › FilterMutatedTarget**: mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle → mutation Ids Ice:Debuff:ParagonBrittle
- **Attack › Weapon › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: ~~prevent Mutation yes~~
- new **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **Attack › Weapon › Projectile (BaseProjectile) › RemoveMutatorsFromBloon**: mutator Id List Ice:Debuff:Embrilttlement

> [!abstract]- Full stats at 500
> - **Tower** range 25
> - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 40
>     - **Slow** layers 6 · cascade Mutators yes · lasts ∞s · multiplier 1
>     - **Lifetime** lasts 0.05s
>     - **Damage** damage 5 · max damage -1
>     - **Applies to bloon** layers 6 · lasts 1.5s
>       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>         - **Projectile (Shard)** max pierce 3 · pierce 3
>           - **Damage** damage 5 · max damage -1 · can't damage Lead
>           - **Travel** speed 250 · lasts 0.16s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **Emission** spread 360° · count 6
>     - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
>     - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>       - **Damage** damage 5 · max damage -1
>     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>     - **AddBonusDamagePerHitToBloon** lasts 3s · per Hit Damage Addition 4 · layers 6
>       - **FilterMutatedTarget** mutation Ids Ice:Debuff:ParagonBrittle
>     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75
>     - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>     - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.56s
>     - **Projectile (BaseProjectile)** pierce 40
>       - **Slow** layers 6 · cascade Mutators yes · lasts ∞s · multiplier 1
>       - **Lifetime** lasts 0.05s
>       - **Damage** damage 5 · max damage -1
>       - **Applies to bloon** layers 6 · lasts 1.5s
>         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>           - **Projectile (Shard)** max pierce 3 · pierce 3
>             - **Damage** damage 5 · max damage -1 · can't damage Lead
>             - **Travel** speed 250 · lasts 0.16s
>             - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>           - **Emission** spread 360° · count 6
>       - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
>       - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>         - **Damage** damage 5 · max damage -1
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>       - **AddBonusDamagePerHitToBloon** lasts 3s · per Hit Damage Addition 4 · layers 6
>         - **FilterMutatedTarget** mutation Ids Ice:Debuff:ParagonBrittle
>       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75
>       - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>       - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Enhanced Freeze**
**$200** · E $170 · H $215 · I $240
Total $600 · XP to unlock 160
*Attacks faster and freezes for longer.*
%% col-break:68 %%
**Changes** (010)
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: lasts 1.5s → lasts 1.75s
- **Attack › Weapon**: cooldown 2.4s → cooldown 1.8s
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: lasts 1.5s → lasts 1.75s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Deep Freeze**
**$300** · E $255 · H $325 · I $360
Total $900 · XP to unlock 500
*Increases pierce, freezes an extra layer and freeze lasts longer.*
%% col-break:68 %%
**Changes** (020)
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile)**: pierce 40 → pierce 45
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: layers 2 → layers 3 · lasts 1.75s → lasts 2.2s
- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 40 → pierce 45
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: layers 2 → layers 3 · lasts 1.75s → lasts 2.2s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Arctic Wind**
**$2,750** · E $2,340 · H $2,970 · I $3,300
Total $3,650 · XP to unlock 2,500
*Gains a super cold aura that slows Bloons and freezes water nearby.*
%% col-break:68 %%
**Changes** (030)
- new **SlowBloonsZone**: zone Radius 25 · speed Scale 0.6 · radius Offset 5
- new **SlowBloonsZone › FilterOutTag (ArcticWindZoneBloon)**: tag Ice · disable When Support Mutator IDs false
- new **SlowBloonsZone › FilterOutTag (ArcticWindZoneBloon) #2**: tag Lead · disable When Support Mutator IDs false
- new **SlowBloonsZone › FilterMoab**: flip yes
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FreezeModifierForTags**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FreezeModifierForTags**

> [!abstract]- Full stats at 030
> - **Tower** range 20
> - **FreezeNearbyWater** area Height Offset 1
> - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 45
>     - **FilterOutTag** tag Moabs
>     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Lifetime** lasts 0.05s
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.8s
>     - **Projectile (BaseProjectile)** pierce 45
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Lifetime** lasts 0.05s
>         - **FilterOutTag** tag Moabs
>         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
>         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **FilterOutTag** tag Moabs
> - **SlowBloonsZone** zone Radius 25 · speed Scale 0.6 · radius Offset 5
>   - **FilterOutTag (ArcticWindZoneBloon)** tag Ice · disable When Support Mutator IDs false
>   - **FilterOutTag (ArcticWindZoneBloon) #2** tag Lead · disable When Support Mutator IDs false
>   - **FilterMoab** flip yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Snowstorm**
**$4,750** · E $4,040 · H $5,130 · I $5,700
Total $8,400 · XP to unlock 8,500
*Snowstorm Ability: Freezes all regular Bloons on screen, briefly freezes White, Zebra, and Camo, and slows MOAB-class.*
%% col-break:68 %%
**Changes** (040)
- **Tower**: range 20 → range 30
- **LinkProjectileRadiusToTowerRange**: base Tower Range 20 → base Tower Range 30
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: lasts 2.2s → lasts 3s
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: lasts 2.2s → lasts 3s
- **SlowBloonsZone**: zone Radius 25 → zone Radius 35
- new **Ability (Snowstorm)**: cooldown 30s
- new **Ability (Snowstorm) › Activates attack**: lasts 0.5s
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon**: cooldown 99999s
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile)**: pierce ∞
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze**: layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze › Damage**: damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Damage**: damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › FreezeModifierForTags**: freeze Id Snowstorm:Regular:Freeze · freeze Time Multiplier 0.5
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › SlowModifierForTag**: tag Moabs · slow Id Permafrost:Normal · slow Multiplier 1 · prevent Mutation yes
- new **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › AddHeatToBloon**: heat Amount -2000

> [!abstract]- Full stats at 040
> - **Tower** range 30
> - **FreezeNearbyWater** area Height Offset 1
> - **LinkProjectileRadiusToTowerRange** base Tower Range 30 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 45
>     - **FilterOutTag** tag Moabs
>     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Lifetime** lasts 0.05s
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 3s
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.8s
>     - **Projectile (BaseProjectile)** pierce 45
>       - **FilterOutTag** tag Moabs
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Lifetime** lasts 0.05s
>         - **FilterOutTag** tag Moabs
>         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 3s
>         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **FilterOutTag** tag Moabs
> - **SlowBloonsZone** zone Radius 35 · speed Scale 0.6 · radius Offset 5
>   - **FilterOutTag (ArcticWindZoneBloon)** tag Ice · disable When Support Mutator IDs false
>   - **FilterOutTag (ArcticWindZoneBloon) #2** tag Lead · disable When Support Mutator IDs false
>   - **FilterMoab** flip yes
> - **Ability (Snowstorm)** cooldown 30s
>   - **Activates attack** lasts 0.5s
>     - **Attack (Snowstorm)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (SnowstormProjectile)** pierce ∞
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Lifetime** lasts 0.05s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Freeze** layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
>             - **Damage** damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
>           - **Damage** damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
>           - **FreezeModifierForTags** freeze Id Snowstorm:Regular:Freeze · freeze Time Multiplier 0.5
>           - **SlowModifierForTag** tag Moabs · slow Id Permafrost:Normal · slow Multiplier 1 · prevent Mutation yes
>           - **AddHeatToBloon** heat Amount -2000
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Absolute Zero**
**$21,000** · E $17,850 · H $22,680 · I $25,200
Total $29,400 · XP to unlock 27,500
*Each attack freezes all Bloons everywhere for a short time. Snowstorm freezes all Bloon types for even longer while greatly increasing attack speed of all Ice Monkeys for the duration.*
%% col-break:68 %%
**Changes** (050)
- **Tower**: range 30 → range 40
- **LinkProjectileRadiusToTowerRange**: base Tower Range 30 → base Tower Range 40
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile)**: pierce 45 → pierce 300
- **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**: layers 3 → layers 8
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › SlowModifierForTag (RegularBloonPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
- new **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile)**: pierce 999
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › FilterOveridingMutatedTarget**: mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Filter › FilterOveridingMutatedTarget**: mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Freeze**: layers 1 · cascade Mutators yes · apply After Damage yes · lasts 0.6s
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Freeze › Damage**: damage 1 · max damage -1 · can't damage Lead, White
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Damage**: damage 1 · max damage -1 · can't damage Lead, White
- new **Attack › Weapon › MultiEmission › Projectile (GlobalProjectile) › Bonus damage (Ceramic)**: +3 damage vs Ceramic
- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 45 → pierce 300
- **Attack › Weapon › Projectile (BaseProjectile) › Freeze**: layers 3 → layers 8
- new **Attack › Weapon › Projectile (BaseProjectile) › SlowModifierForTag (RegularBloonPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
- new **Attack › Weapon › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
- **SlowBloonsZone**: speed Scale 0.6 → speed Scale 0.4 · bloon Tag Moabs · bloon Tags Moabs
- new **SlowBloonsZone (SlowMoabs)**: zone Radius 35 · speed Scale 0.7 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
- new **Ability (Absolute Zero)**: cooldown 25s
- new **Ability (Absolute Zero) › Activates attack**: lasts 0.5s
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon**: cooldown 99999s
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile)**: pierce ∞
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze**: layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze › Damage**: damage 1 · ignore Immunity Destroy yes
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Damage**: damage 1 · ignore Immunity Destroy yes
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › AddHeatToBloon**: heat Amount -6000
- new **Ability (Absolute Zero) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › DamageModifierForBloonState**: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
- new **Ability (Absolute Zero) › ActivateRateSupportZone**: range ∞ · rate Modifier 0.6667 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
- new **Ability (Absolute Zero) › ActivateRateSupportZone › FilterInBaseTowerId**: base Ids IceMonkey
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **Attack › Filter › FilterOutTag**
- removed **SlowBloonsZone › FilterOutTag (ArcticWindZoneBloon)**
- removed **SlowBloonsZone › FilterOutTag (ArcticWindZoneBloon) #2**
- removed **SlowBloonsZone › FilterMoab**
- removed **Ability (Snowstorm)**
- removed **Ability (Snowstorm) › Activates attack**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm)**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile)**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › FilterBloonIfDamageType**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Lifetime**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Filter › FilterBloonIfDamageType**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Freeze › Damage**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › Damage**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › FreezeModifierForTags**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › SlowModifierForTag**
- removed **Ability (Snowstorm) › Activates attack › Attack (Snowstorm) › Weapon › Projectile (SnowstormProjectile) › AddHeatToBloon**

> [!abstract]- Full stats at 050
> - **Tower** range 40
> - **FreezeNearbyWater** area Height Offset 1
> - **LinkProjectileRadiusToTowerRange** base Tower Range 40 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 300
>     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Lifetime** lasts 0.05s
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>     - **Freeze** layers 8 · cascade Mutators yes · apply After Damage yes · lasts 3s
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.8s
>       - **Projectile (GlobalProjectile)** pierce 999
>         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
>         - **Lifetime** lasts 0.05s
>           - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
>         - **Freeze** layers 1 · cascade Mutators yes · apply After Damage yes · lasts 0.6s
>           - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>         - **Bonus damage (Ceramic)** +3 damage vs Ceramic
>     - **Projectile (BaseProjectile)** pierce 300
>       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Lifetime** lasts 0.05s
>         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>       - **Freeze** layers 8 · cascade Mutators yes · apply After Damage yes · lasts 3s
>         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - **SlowBloonsZone** zone Radius 35 · speed Scale 0.4 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs
> - **SlowBloonsZone (SlowMoabs)** zone Radius 35 · speed Scale 0.7 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
> - **Ability (Absolute Zero)** cooldown 25s
>   - **Activates attack** lasts 0.5s
>     - **Attack (Snowstorm)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (SnowstormProjectile)** pierce ∞
>           - **Lifetime** lasts 0.05s
>           - **Freeze** layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
>             - **Damage** damage 1 · ignore Immunity Destroy yes
>           - **Damage** damage 1 · ignore Immunity Destroy yes
>           - **AddHeatToBloon** heat Amount -6000
>           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
>   - **ActivateRateSupportZone** range ∞ · rate Modifier 0.6667 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
>     - **FilterInBaseTowerId** base Ids IceMonkey
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Larger Radius**
**$150** · E $130 · H $160 · I $180
Total $550 · XP to unlock 160
*Larger freeze area.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 20 → range 27
- **LinkProjectileRadiusToTowerRange**: base Tower Range 20 → base Tower Range 27 · display Radius 20 → display Radius 27
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Re-Freeze**
**$200** · E $170 · H $215 · I $240
Total $750 · XP to unlock 500
*Can re-freeze Bloons that are already frozen.*
%% col-break:68 %%
**Changes** (002)
- no stat change in the model (effect is a crosspath or visual)
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Cryo Cannon**
**$1,900** · E $1,615 · H $2,050 · I $2,280
Total $2,650 · XP to unlock 2,500
*Rapidly shoots smaller ice bombs over longer range.*
%% col-break:68 %%
**Changes** (003)
- **Tower**: range 27 → range 46
- new **SwitchTargetSupplierOnUpgrade**: target Supplier Name First
- **Attack › Weapon**: cooldown 2.4s → cooldown 1.2s
- new **Attack › Weapon › Projectile (Cryo)**: max pierce 1 · pierce 1
- new **Attack › Weapon › Projectile (Cryo) › Travel**: speed 300 · lasts 0.2s
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile)**: pierce 40
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**: mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Filter › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**: mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 1
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Freeze**: layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Freeze › Damage**: damage 1 · max damage -1 · can't damage Lead, White
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Damage**: damage 1 · max damage -1 · can't damage Lead, White
- removed **LinkProjectileRadiusToTowerRange**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile)**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FilterBloonIfDamageType**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Lifetime**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Filter › FilterBloonIfDamageType**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Freeze › Damage**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › Damage**
- removed **LinkProjectileRadiusToTowerRange › Projectile (BaseProjectile) › FreezeModifierForTags**
- removed **Attack › Weapon › Projectile (BaseProjectile)**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Lifetime**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Filter › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Freeze**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Freeze › Damage**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Damage**
- removed **Attack › Weapon › Projectile (BaseProjectile) › FreezeModifierForTags**

> [!abstract]- Full stats at 003
> - **Tower** range 46
> - **SwitchTargetSupplierOnUpgrade** target Supplier Name First
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.2s
>     - **Projectile (Cryo)** max pierce 1 · pierce 1
>       - **Travel** speed 300 · lasts 0.2s
>         - **Projectile (BaseProjectile)** pierce 40
>           - **FilterOutTag** tag Moabs
>           - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Lifetime** lasts 0.05s
>             - **FilterOutTag** tag Moabs
>             - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>           - **Damage** damage 1 · max damage -1 · can't damage Lead, White
>     - **FilterOutTag** tag Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Icicles**
**$2,750** · E $2,340 · H $2,970 · I $3,300
Total $5,400 · XP to unlock 9,000
*Does bonus damage to MOAB-Class Bloons. Frozen Bloons grow sharp icicles that can pop Bloons that touch them.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon**: cooldown 1.2s → cooldown 0.75s
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Freeze › Damage**: damage 1 → damage 2
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Damage**: damage 1 → damage 2
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon**: layers ∞ · lasts 1.5s · chance 0.25
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle)**: max pierce 6 · pierce 6
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › FilterMutatedTarget**: mutation Ids Ice, AbsoluteZero
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 5
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › Damage**: damage 6 · max damage 6 · can't damage Lead
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › Lifetime**: lasts ∞s
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › Filter › FilterMutatedTarget**: mutation Ids Ice, AbsoluteZero
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 5
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › ClearHitBloons**: every 0.2
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › RemoveMutatorsFromBloon**: mutator Id List Ice:Icicles
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (nomoabslow)**: tag Moabs · slow Id Ice · slow Multiplier 1 · reset To Unmodified yes
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (nomoabperma)**: tag Moabs · slow Id Permafrost · slow Multiplier 1 · reset To Unmodified yes
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Bonus damage (Moabs)**: +8 damage vs Moabs
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › AddHeatToBloon**: heat Amount -50
- removed **SwitchTargetSupplierOnUpgrade**
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › FilterOutTag**
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › FilterOveridingMutatedTarget**
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Filter › FilterOutTag**
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Filter › FilterOveridingMutatedTarget**
- removed **Attack › Filter › FilterOutTag**

> [!abstract]- Full stats at 004
> - **Tower** range 46
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.75s
>     - **Projectile (Cryo)** max pierce 1 · pierce 1
>       - **Travel** speed 300 · lasts 0.2s
>         - **Projectile (BaseProjectile)** pierce 40
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Lifetime** lasts 0.05s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 2 · max damage -1 · can't damage Lead, White
>           - **Damage** damage 2 · max damage -1 · can't damage Lead, White
>           - **Applies to bloon** layers ∞ · lasts 1.5s · chance 0.25
>               - **Projectile (Icicle)** max pierce 6 · pierce 6
>                 - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
>                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
>                 - **Damage** damage 6 · max damage 6 · can't damage Lead
>                 - **Lifetime** lasts ∞s
>                   - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
>                   - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
>                 - **ClearHitBloons** every 0.2
>           - **RemoveMutatorsFromBloon** mutator Id List Ice:Icicles
>           - **SlowModifierForTag (nomoabslow)** tag Moabs · slow Id Ice · slow Multiplier 1 · reset To Unmodified yes
>           - **SlowModifierForTag (nomoabperma)** tag Moabs · slow Id Permafrost · slow Multiplier 1 · reset To Unmodified yes
>           - **Bonus damage (Moabs)** +8 damage vs Moabs
>           - **AddHeatToBloon** heat Amount -50
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Icicle Impale**
**$30,000** · E $25,500 · H $32,400 · I $36,000
Total $35,400 · XP to unlock 30,000
*Shoots huge icicle spikes that do huge damage to MOAB-Class Bloons and freezes them.*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Freeze**: can Freeze Moabs yes
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Freeze › Damage**: can't damage Lead, White → can't damage Lead
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Damage**: can't damage Lead, White → can't damage Lead
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Applies to bloon › CarryProjectile › Projectile (Icicle) › AddHeatToBloon**: heat Amount -10
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (RegularBloonPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
- new **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (MoabPermafrost)**: tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › Bonus damage (Moabs)**: +8 damage vs Moabs → +48 damage vs Moabs
- **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › AddHeatToBloon**: heat Amount -50 → heat Amount -500
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (nomoabslow)**
- removed **Attack › Weapon › Projectile (Cryo) › On hit › Projectile (BaseProjectile) › SlowModifierForTag (nomoabperma)**

> [!abstract]- Full stats at 005
> - **Tower** range 46
> - **FreezeNearbyWater** area Height Offset 1
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.75s
>     - **Projectile (Cryo)** max pierce 1 · pierce 1
>       - **Travel** speed 300 · lasts 0.2s
>         - **Projectile (BaseProjectile)** pierce 40
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Lifetime** lasts 0.05s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
>           - **Freeze** layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>             - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Applies to bloon** layers ∞ · lasts 1.5s · chance 0.25
>               - **Projectile (Icicle)** max pierce 6 · pierce 6
>                 - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
>                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
>                 - **Damage** damage 6 · max damage 6 · can't damage Lead
>                 - **Lifetime** lasts ∞s
>                   - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
>                   - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
>                 - **ClearHitBloons** every 0.2
>                 - **AddHeatToBloon** heat Amount -10
>           - **RemoveMutatorsFromBloon** mutator Id List Ice:Icicles
>           - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>           - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
>           - **Bonus damage (Moabs)** +48 damage vs Moabs
>           - **AddHeatToBloon** heat Amount -500
%% col-end %%

## Paragon

**Herald of Everfrost** · **$300,000** · E $255,000 · H $324,000 · I $360,000
*As the eternal frost descends and cold reigns supreme, even the baddest of Bloons are helpless against its icy grasp.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 46
> - **LinkProjectileRadiusToTowerRange** base Tower Range 46 · display Radius 20
>   - **Projectile (BaseProjectile)** pierce 40
>     - **Slow** layers 6 · cascade Mutators yes · lasts ∞s · multiplier 1
>     - **Lifetime** lasts 0.05s
>     - **Damage** damage 5 · max damage -1
>     - **Applies to bloon** layers 6 · lasts 1.5s
>       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>         - **Projectile (Shard)** max pierce 3 · pierce 3
>           - **Damage** damage 5 · max damage -1 · can't damage Lead
>           - **Travel** speed 250 · lasts 0.16s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **Emission** spread 360° · count 6
>     - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
>     - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>       - **Damage** damage 5 · max damage -1
>     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
>     - **AddBonusDamagePerHitToBloon** lasts 3s · per Hit Damage Addition 4 · layers 6
>       - **FilterMutatedTarget** mutation Ids Ice:Debuff:ParagonBrittle
>     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
>     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75
>     - **Bonus damage (Ceramic)** +5 damage vs Ceramic
>     - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement
> - **FreezeNearbyWater** display Priority 3
> - **SwitchTargetSupplierOnUpgrade** target Supplier Name First
> - **Attack** camo ✓
>   - **Weapon** cooldown 4s
>     - **Projectile (BaseProjectile)** pierce ∞
>       - **Splits into** fraction 1
>         - **Projectile (BeamHitProjectile)** pierce 500
>           - **Damage** damage 600
>           - **Bonus damage (Boss)** +6000 damage vs Boss
>           - **Applies to bloon** layers ∞ · lasts 1.5s
>               - **Projectile (Icicle)** pierce ∞
>                 - **FilterMutatedTarget** mutation Ids Icicles
>                 - **Damage** damage 10
>                 - **Bonus damage (Moabs)** +40 damage vs Moabs
>                 - **Bonus damage (Boss)** +300 damage vs Boss · apply Over Max Damage yes
>                 - **Lifetime** lasts ∞s
>                   - **FilterMutatedTarget** mutation Ids Icicles
>                 - **ClearHitBloons** every 0.2
>           - **AddHeatToBloon** heat Amount -600
>           - **Freeze** layers 6 · can Freeze Moabs yes · cascade Mutators yes · lasts 10s
>             - **Damage** damage 600
>           - **Lifetime** lasts 0.05s
>         - **LineProjectileEmission** use Tower Rotation yes · end Projectile Shares Pierce yes
>           - **Projectile (BeamHitProjectile)** pierce 500
>             - **Damage** damage 600
>             - **Bonus damage (Boss)** +6000 damage vs Boss
>             - **Applies to bloon** layers ∞ · lasts 1.5s
>                 - **Projectile (Icicle)** pierce ∞
>                   - **FilterMutatedTarget** mutation Ids Icicles
>                   - **Damage** damage 10
>                   - **Bonus damage (Moabs)** +40 damage vs Moabs
>                   - **Bonus damage (Boss)** +300 damage vs Boss · apply Over Max Damage yes
>                   - **Lifetime** lasts ∞s
>                     - **FilterMutatedTarget** mutation Ids Icicles
>                   - **ClearHitBloons** every 0.2
>             - **AddHeatToBloon** heat Amount -600
>             - **Freeze** layers 6 · can Freeze Moabs yes · cascade Mutators yes · lasts 10s
>               - **Damage** damage 600
>             - **Lifetime** lasts 0.05s
>       - **Splits into #2** fraction 1
>         - **Projectile (ShardSpawnerSpawner)** pierce ∞ · cant Create Sub Projectiles yes
>           - **Travel** speed 150 · lasts 4s
>           - **CreateProjectileOnInterval** target Type 0 · is Buffed By Rate yes
>             - **Projectile (ShardSpawner)** pierce ∞
>               - **Lifetime** lasts 0.5s
>                 - **Projectile (Shard)** pierce 25
>                   - **Damage** damage 25 · max damage -1
>                   - **Bonus damage (Moabs)** +50 damage vs Moabs
>                   - **Bonus damage (Boss)** +125 damage vs Boss
>                   - **TravelStraitSlowdown** speed 350 · lasts 0.1143s · slowdown Speed 35 · min Speed 50 · max Distance 40.83
>                   - **AddHeatToBloon** heat Amount -60
>                 - **Emission** spread 360° · offset 45 · count 6
>       - **Lifetime** lasts 0.05s
>     - **AlternateProjectile** every 5
>       - **Projectile (SnowstormProjectile)** pierce ∞
>         - **Damage** damage 10
>         - **Lifetime** lasts 0.05s
>         - **Freeze** layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
>           - **Damage** damage 10
>         - **FreezeModifierForTags** freeze Time Multiplier 0.5
>         - **Slow** layers 6 · lasts ∞s · multiplier 1
>         - **AddHeatToBloon** heat Amount -6000
>         - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 200 · must Be Modified yes
>         - **SlowModifierForTag** tag Moabs · slow Id Permafrost:Normal · slow Multiplier 0.75
>         - **SlowModifierForTag #2** tag Moabs · slow Id Permafrost:Normal · slow Multiplier 0.5 · make Not Tag yes
>         - **Applies to bloon** layers ∞ · lasts 10s
>           - **IncreaseDamageFromType** amount 40 · damage Types Cold, Frigid, Glacier
>         - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **AddBonusDamagePerHitToBloon** lasts 10s · per Hit Damage Addition 8 · layers ∞ · cascade Mutators yes
>         - **Applies to bloon #2** layers ∞ · lasts ∞s
>           - **IgnoreDmgImmunity** remove Bloon Properties 17 · chance 1
>         - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement, Ice:Debuff:SuperBrittle
> - **SlowBloonsZone** zone Radius 46 · speed Scale 0.1 · bloon Tag Moabs · bloon Tags Moabs
> - **SlowBloonsZone (SlowMoabs)** zone Radius 46 · speed Scale 0.55 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
> - **Ability (Eclipse of Fimbulwinter)** cooldown 90s
>   - **AbilityTriggerEclipse** fade In Duration 5 · dark Duration 20 · dark Amount 0.8 · fade Out Duration 1 · colour 0.7922 · ability Trigger Eclipse Model 5 0.5882
>   - **CreateProjectileOnAbilityActivate** chance 1
>     - **Projectile (ExplosionSpawner)** pierce ∞ · cant Create Sub Projectiles yes
>       - **Lifetime** use Round Time yes · lasts 5.05s
>       - **CreateProjectileOnInterval** target Type 0 · only Emit Once yes
>         - **Projectile (FreezeExplosion)** pierce ∞
>           - **Lifetime** lasts 0.05s
>           - **Freeze** layers ∞ · can Freeze Moabs yes · cascade Mutators yes · lasts 10s
>           - **FreezeModifierForTags** freeze Id IceParagon:EclipseFreeze · freeze Time Multiplier 0.5
>           - **Slow** layers ∞ · cascade Mutators yes · lasts ∞s · multiplier 1 · chance 1
>           - **AddHeatToBloon** heat Amount ∞
>           - **SlowModifierForTag** tag Bad · slow Id IceParagon:EclipsePermafrost · reset To Unmodified yes
>           - **SlowModifierForTag #2** tag Moabs · slow Id IceParagon:EclipsePermafrost · slow Multiplier 0.5
>           - **SlowModifierForTag #3** tag Moabs · slow Id IceParagon:EclipsePermafrost · slow Multiplier 0.25 · make Not Tag yes
>   - **ActivateSlowZoneOnAbility (EclipseSlowBad)** zone Radius ∞ · lifetime 25 · speed Scale 0.9 · bloon Tag Bad · bloon Tags Bad · inclusive yes
>     - **FilterOutTag** tag Boss · disable When Support Mutator IDs false
>   - **ActivateSlowZoneOnAbility (EclipseSlowBoss)** zone Radius ∞ · lifetime 25 · speed Scale 0.95 · bloon Tag Boss · bloon Tags Boss · inclusive yes
>   - **ActivateSlowZoneOnAbility (EclipseSlowNormal)** zone Radius ∞ · lifetime 25 · speed Scale 0.7 · bloon Tag Bad · bloon Tags Bad
