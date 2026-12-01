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

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *Pops and freezes nearby Bloons for a short time. Frozen Bloons are immune to sharp damage. Can't freeze White, Zebra or Lead Bloons. Can be placed on land and water.*
> **Cost** **$400** · E $340 · H $430 · I $480 ([[Costs and XP|difficulty prices]])
> **Placed on** land, water · **Range** 20 · **Damage** 1 · **Pierce** — · **Cooldown** 2.4s · **Camo** ✗ · **Can't damage** Lead, White ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Ice Monkey.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 2-0-0 Cold Snap · 0-5-0 Absolute Zero | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✗ | 3-0-0 Ice Shards · 0-0-4 Icicles · 0-4-0 Snowstorm | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✓ | — | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | 2-0-0 Cold Snap · 0-4-0 Snowstorm | [[Damage and Immunities#Help with Camo\|16 effects]] |

**Helps other towers**
- Camo: removes camo from bloons it hits (permanently) (3-0-0 Ice Shards)
- Lead: bloons it hits lose Lead immunity for 2s, so any tower can pop them (4-0-0 Embrittlement (stronger at 5-0-0))

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $400 | $400 | 1 | — | 2.4 | 20 | ✗ | Lead, White |
| **1-0-0** | Permafrost | $150 | $550 | 1 | — | 2.4 | 20 | ✗ | Lead, White |
| **2-0-0** | Cold Snap | $350 | $900 | 1 | — | 2.4 | 20 | ✓ | White |
| **3-0-0** | Ice Shards | $1,500 | $2,400 | 1 | 40 | 2.4 | 25 | ✓ | White |
| **4-0-0** | Embrittlement | $2,300 | $4,700 | 1 | 40 | 2.4 | 25 | ✓ | White |
| **5-0-0** | Super Brittle | $28,000 | $32,700 | 5 | 40 | 1.56 | 25 | ✓ | — |
| **0-1-0** | Enhanced Freeze | $200 | $600 | 1 | — | 1.8 | 20 | ✗ | Lead, White |
| **0-2-0** | Deep Freeze | $300 | $900 | 1 | — | 1.8 | 20 | ✗ | Lead, White |
| **0-3-0** | Arctic Wind | $2,750 | $3,650 | 1 | — | 1.8 | 20 | ✗ | Lead, White |
| **0-4-0** | Snowstorm | $4,750 | $8,400 | 1 | — | 1.8 | 30 | ✗ | Lead, White |
| **0-5-0** | Absolute Zero | $21,000 | $29,400 | 1 | — | 1.8 | 40 | ✗ | Lead, White |
| **0-0-1** | Larger Radius | $150 | $550 | 1 | — | 2.4 | 27 | ✗ | Lead, White |
| **0-0-2** | Re-Freeze | $200 | $750 | 1 | — | 2.4 | 27 | ✗ | Lead, White |
| **0-0-3** | Cryo Cannon | $1,900 | $2,650 | 1 | — | 1.2 | 46 | ✗ | Lead, White |
| **0-0-4** | Icicles | $2,750 | $5,400 | 2 | — | 0.75 | 46 | ✗ | Lead, White |
| **0-0-5** | Icicle Impale | $30,000 | $35,400 | 2 | — | 0.75 | 46 | ✗ | Lead |
| Paragon | Herald of Everfrost | $300,000 |  | 600 | 500 | 4 | 46 | ✓ | — |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Permafrost · $150
> ![[BTD6 Ice Monkey 1-0-0.png|100]]
> *Bloons move slowly even after thawing out.*
> E $130 · H $160 · I $180 · XP 160 · total $550
>
> **Changes**
> - new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 20
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 2 · Cold Snap · $350
> ![[BTD6 Ice Monkey 2-0-0.png|100]]
> *Can freeze and pop Lead and Camo Bloons.*
> E $300 · H $380 · I $420 · XP 500 · total $900
>
> **Changes**
> - can't damage White
> - camo ✓
> - loses FilterBloonIfDamageType
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 20
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 3 · Ice Shards · $1,500
> ![[BTD6 Ice Monkey 3-0-0.png|100]]
> *Removes Camo and Regrow properties when damaging Bloons. Razor sharp shards fly out when Frozen Bloons pop.*
> E $1,275 · H $1,620 · I $1,800 · XP 2,500 · total $2,400
>
> **Changes**
> - range +5 (20→25)
> - LinkProjectileRadiusToTowerRange: base Tower Range +5 (20→25)
> - new Applies to bloon: layers 2 · lasts 1.5s
> - new EmitOnPop: pierce Override -1 · ignore Same Frame Degrade yes
> - new Projectile (Shard): max pierce 3 · pierce 3
> - new Damage: damage 2 · max damage -1 · can't damage Lead
> - new Travel: speed 250 · lasts 0.08s
> - new Emission: spread 360° · count 3
> - new RemoveBloonModifiers: cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> - loses FreezeModifierForTags
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 25
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >     - **Lifetime** lasts 0.05s
> >     - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **Applies to bloon** layers 2 · lasts 1.5s
> >       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >         - **Projectile (Shard)** max pierce 3 · pierce 3
> >           - **Damage** damage 2 · max damage -1 · can't damage Lead
> >           - **Travel** speed 250 · lasts 0.08s
> >         - **Emission** spread 360° · count 3
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> >       - **Lifetime** lasts 0.05s
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **Applies to bloon** layers 2 · lasts 1.5s
> >         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >           - **Projectile (Shard)** max pierce 3 · pierce 3
> >             - **Damage** damage 2 · max damage -1 · can't damage Lead
> >             - **Travel** speed 250 · lasts 0.08s
> >           - **Emission** spread 360° · count 3
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> >     - **FilterOutTag** tag Moabs

> [!info]- 4 · Embrittlement · $2,300
> ![[BTD6 Ice Monkey 4-0-0.png|100]]
> *Can hit MOAB-class Bloons. All hit Bloons become brittle, taking extra damage while frozen, and losing Lead immunity for a short time.*
> E $1,955 · H $2,485 · I $2,760 · XP 8,250 · total $4,700
>
> **Changes**
> - Slow: layers +1 (2→3)
> - Slow: multiplier +0.5 (0.5→1)
> - Applies to bloon: layers +1 (2→3)
> - new RemoveBloonModifiers: cleanse Regen yes · cleanse Camo yes
> - new RemoveDamageTypeModifier: lasts 2s · layers 3 · bloon Properties To Remove 17
> - Freeze: layers +1 (2→3)
> - new AddBonusDamagePerHitToBloon: lasts 2s · per Hit Damage Addition 1 · layers 3
> - new FilterMutatedTarget: mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
> - new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> - new SlowModifierForTag (MoabPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - loses FilterOutTag
> - loses FilterOveridingMutatedTarget
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 25
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **Slow** layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1
> >     - **Lifetime** lasts 0.05s
> >     - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **Applies to bloon** layers 3 · lasts 1.5s
> >       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >         - **Projectile (Shard)** max pierce 3 · pierce 3
> >           - **Damage** damage 2 · max damage -1 · can't damage Lead
> >           - **Travel** speed 250 · lasts 0.08s
> >           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
> >         - **Emission** spread 360° · count 3
> >     - **RemoveDamageTypeModifier** lasts 2s · layers 3 · bloon Properties To Remove 17
> >     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> >     - **AddBonusDamagePerHitToBloon** lasts 2s · per Hit Damage Addition 1 · layers 3
> >       - **FilterMutatedTarget** mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
> >     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **Slow** layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1
> >       - **Lifetime** lasts 0.05s
> >       - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **Applies to bloon** layers 3 · lasts 1.5s
> >         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >           - **Projectile (Shard)** max pierce 3 · pierce 3
> >             - **Damage** damage 2 · max damage -1 · can't damage Lead
> >             - **Travel** speed 250 · lasts 0.08s
> >             - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
> >           - **Emission** spread 360° · count 3
> >       - **RemoveDamageTypeModifier** lasts 2s · layers 3 · bloon Properties To Remove 17
> >       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage White
> >       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> >       - **AddBonusDamagePerHitToBloon** lasts 2s · per Hit Damage Addition 1 · layers 3
> >         - **FilterMutatedTarget** mutation Ids Ice:Debuff:SuperBrittle, Ice:Debuff:ParagonBrittle
> >       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes

> [!info]- 5 · Super Brittle · $28,000
> ![[BTD6 Ice Monkey 5-0-0.png|100]]
> *Bloons take huge damage while frozen, while Ice Shards rip through Ceramic Bloons like paper!*
> E $23,800 · H $30,240 · I $33,600 · XP 25,000 · total $32,700
>
> **Changes**
> - Slow: layers +3 (3→6)
> - damage +4 (1→5)
> - now pops all types
> - Applies to bloon: layers +3 (3→6)
> - damage +3 (2→5)
> - lifespan +0.08 (0.08→0.16)
> - Emission: count +3 (3→6)
> - RemoveDamageTypeModifier: lifespan +1 (2→3)
> - RemoveDamageTypeModifier: layers +3 (3→6)
> - Freeze: layers +3 (3→6)
> - AddBonusDamagePerHitToBloon: lifespan +1 (2→3)
> - AddBonusDamagePerHitToBloon: per Hit Damage Addition +3 (1→4)
> - AddBonusDamagePerHitToBloon: layers +3 (3→6)
> - FilterMutatedTarget: mutation Ids Ice:Debuff:ParagonBrittle
> - ~~prevent Mutation yes~~
> - new Bonus damage (Ceramic): +5 damage vs Ceramic
> - new RemoveMutatorsFromBloon: mutator Id List Ice:Debuff:Embrilttlement
> - cooldown -35% (2.4→1.56s)
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 25
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 25 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **Slow** layers 6 · cascade Mutators yes · lasts ∞s · multiplier 1
> >     - **Lifetime** lasts 0.05s
> >     - **Damage** damage 5 · max damage -1 · pops all types
> >     - **Applies to bloon** layers 6 · lasts 1.5s
> >       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >         - **Projectile (Shard)** max pierce 3 · pierce 3
> >           - **Damage** damage 5 · max damage -1 · can't damage Lead
> >           - **Travel** speed 250 · lasts 0.16s
> >           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
> >         - **Emission** spread 360° · count 6
> >     - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
> >     - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 5 · max damage -1 · pops all types
> >     - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> >     - **AddBonusDamagePerHitToBloon** lasts 3s · per Hit Damage Addition 4 · layers 6
> >       - **FilterMutatedTarget** mutation Ids Ice:Debuff:ParagonBrittle
> >     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75
> >     - **Bonus damage (Ceramic)** +5 damage vs Ceramic
> >     - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.56s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **Slow** layers 6 · cascade Mutators yes · lasts ∞s · multiplier 1
> >       - **Lifetime** lasts 0.05s
> >       - **Damage** damage 5 · max damage -1 · pops all types
> >       - **Applies to bloon** layers 6 · lasts 1.5s
> >         - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
> >           - **Projectile (Shard)** max pierce 3 · pierce 3
> >             - **Damage** damage 5 · max damage -1 · can't damage Lead
> >             - **Travel** speed 250 · lasts 0.16s
> >             - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
> >           - **Emission** spread 360° · count 6
> >       - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
> >       - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 5 · max damage -1 · pops all types
> >       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Only If Damaged yes
> >       - **AddBonusDamagePerHitToBloon** lasts 3s · per Hit Damage Addition 4 · layers 6
> >         - **FilterMutatedTarget** mutation Ids Ice:Debuff:ParagonBrittle
> >       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75
> >       - **Bonus damage (Ceramic)** +5 damage vs Ceramic
> >       - **RemoveMutatorsFromBloon** mutator Id List Ice:Debuff:Embrilttlement

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Enhanced Freeze · $200
> ![[BTD6 Ice Monkey 0-1-0.png|100]]
> *Attacks faster and freezes for longer.*
> E $170 · H $215 · I $240 · XP 160 · total $600
>
> **Changes**
> - Freeze: lifespan +0.25 (1.5→1.75)
> - cooldown -25% (2.4→1.8s)
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 20
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.75s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.8s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.75s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 2 · Deep Freeze · $300
> ![[BTD6 Ice Monkey 0-2-0.png|100]]
> *Increases pierce, freezes an extra layer and freeze lasts longer.*
> E $255 · H $325 · I $360 · XP 500 · total $900
>
> **Changes**
> - Projectile (BaseProjectile): pierce +5 (40→45)
> - Freeze: layers +1 (2→3)
> - Freeze: lifespan +0.45 (1.75→2.2)
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 20
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 45
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.8s
> >     - **Projectile (BaseProjectile)** pierce 45
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 3 · Arctic Wind · $2,750
> ![[BTD6 Ice Monkey 0-3-0.png|100]]
> *Gains a super cold aura that slows Bloons and freezes water nearby.*
> E $2,340 · H $2,970 · I $3,300 · XP 2,500 · total $3,650
>
> **Changes**
> - new SlowBloonsZone: zone Radius 25 · speed Scale 0.6 · radius Offset 5
> - new FilterOutTag (ArcticWindZoneBloon): tag Ice · disable When Support Mutator IDs false
> - new FilterOutTag (ArcticWindZoneBloon) #2: tag Lead · disable When Support Mutator IDs false
> - new FilterMoab: flip yes
> - loses FreezeModifierForTags
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 20
> > - **FreezeNearbyWater** area Height Offset 1
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 20 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 45
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.8s
> >     - **Projectile (BaseProjectile)** pierce 45
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 2.2s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FilterOutTag** tag Moabs
> > - **SlowBloonsZone** zone Radius 25 · speed Scale 0.6 · radius Offset 5
> >   - **FilterOutTag (ArcticWindZoneBloon)** tag Ice · disable When Support Mutator IDs false
> >   - **FilterOutTag (ArcticWindZoneBloon) #2** tag Lead · disable When Support Mutator IDs false
> >   - **FilterMoab** flip yes

> [!info]- 4 · Snowstorm · $4,750
> ![[BTD6 Ice Monkey 0-4-0.png|100]]
> *Snowstorm Ability: Freezes all regular Bloons on screen, briefly freezes White, Zebra, and Camo, and slows MOAB-class.*
> E $4,040 · H $5,130 · I $5,700 · XP 8,500 · total $8,400
>
> **Changes**
> - range +10 (20→30)
> - LinkProjectileRadiusToTowerRange: base Tower Range +10 (20→30)
> - Freeze: lifespan +0.8 (2.2→3)
> - SlowBloonsZone: zone Radius +10 (25→35)
> - new Ability (Snowstorm): cooldown 30s
> - new Activates attack: lasts 0.5s
> - new Attack (Snowstorm): camo ✓ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 99,999s
> - new Projectile (SnowstormProjectile): pierce ∞
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 1
> - new Lifetime: lasts 0.05s
> - new Freeze: layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
> - new Damage: damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
> - new FreezeModifierForTags: freeze Id Snowstorm:Regular:Freeze · freeze Time Multiplier 0.5
> - new SlowModifierForTag: tag Moabs · slow Id Permafrost:Normal · slow Multiplier 1 · prevent Mutation yes
> - new AddHeatToBloon: heat Amount -2000
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 30
> > - **FreezeNearbyWater** area Height Offset 1
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 30 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 45
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 3s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.8s
> >     - **Projectile (BaseProjectile)** pierce 45
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 3s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FilterOutTag** tag Moabs
> > - **SlowBloonsZone** zone Radius 35 · speed Scale 0.6 · radius Offset 5
> >   - **FilterOutTag (ArcticWindZoneBloon)** tag Ice · disable When Support Mutator IDs false
> >   - **FilterOutTag (ArcticWindZoneBloon) #2** tag Lead · disable When Support Mutator IDs false
> >   - **FilterMoab** flip yes
> > - **Ability (Snowstorm)** cooldown 30s
> >   - **Activates attack** lasts 0.5s
> >     - **Attack (Snowstorm)** camo ✓ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 99,999s
> >         - **Projectile (SnowstormProjectile)** pierce ∞
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Lifetime** lasts 0.05s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Freeze** layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
> >             - **Damage** damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
> >           - **Damage** damage 1 · can't damage Lead, Frozen · ignore Immunity Destroy yes
> >           - **FreezeModifierForTags** freeze Id Snowstorm:Regular:Freeze · freeze Time Multiplier 0.5
> >           - **SlowModifierForTag** tag Moabs · slow Id Permafrost:Normal · slow Multiplier 1 · prevent Mutation yes
> >           - **AddHeatToBloon** heat Amount -2000

> [!info]- 5 · Absolute Zero · $21,000
> ![[BTD6 Ice Monkey 0-5-0.png|100]]
> *Each attack freezes all Bloons everywhere for a short time. Snowstorm freezes all Bloon types for even longer while greatly increasing attack speed of all Ice Monkeys for the duration.*
> E $17,850 · H $22,680 · I $25,200 · XP 27,500 · total $29,400
>
> **Changes**
> - range +10 (30→40)
> - LinkProjectileRadiusToTowerRange: base Tower Range +10 (30→40)
> - Projectile (BaseProjectile): pierce +255 (45→300)
> - Freeze: layers +5 (3→8)
> - new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> - new SlowModifierForTag (MoabPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - new Projectile (GlobalProjectile): pierce 999
> - new FilterOveridingMutatedTarget: mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
> - new Lifetime: lasts 0.05s
> - new Freeze: layers 1 · cascade Mutators yes · apply After Damage yes · lasts 0.6s
> - new Damage: damage 1 · max damage -1 · can't damage Lead, White
> - new Bonus damage (Ceramic): +3 damage vs Ceramic
> - SlowBloonsZone: speed Scale −0.2 (0.6→0.4)
> - SlowBloonsZone: bloon Tag Moabs
> - SlowBloonsZone: bloon Tags Moabs
> - new SlowBloonsZone (SlowMoabs): zone Radius 35 · speed Scale 0.7 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
> - new Ability (Absolute Zero): cooldown 25s
> - new Activates attack: lasts 0.5s
> - new Attack (Snowstorm): camo ✓ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 99,999s
> - new Projectile (SnowstormProjectile): pierce ∞
> - new Freeze: layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
> - new Damage: damage 1 · pops all types · ignore Immunity Destroy yes
> - new AddHeatToBloon: heat Amount -6000
> - new DamageModifierForBloonState: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> - new ActivateRateSupportZone: range ∞ · rate Modifier 0.6667 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
> - new FilterInBaseTowerId: base Ids IceMonkey
> - loses FilterOutTag
> - loses FilterOutTag (ArcticWindZoneBloon)
> - loses FilterOutTag (ArcticWindZoneBloon) #2
> - loses FilterMoab
> - loses Ability (Snowstorm)
> - loses Activates attack
> - loses Attack (Snowstorm)
> - loses Weapon
> - loses Projectile (SnowstormProjectile)
> - loses FilterBloonIfDamageType
> - loses Lifetime
> - loses Freeze
> - loses Damage
> - loses FreezeModifierForTags
> - loses SlowModifierForTag
> - loses AddHeatToBloon
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 40
> > - **FreezeNearbyWater** area Height Offset 1
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 40 · display Radius 20
> >   - **Projectile (BaseProjectile)** pierce 300
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 8 · cascade Mutators yes · apply After Damage yes · lasts 3s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >     - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.8s
> >       - **Projectile (GlobalProjectile)** pierce 999
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
> >         - **Lifetime** lasts 0.05s
> >           - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrittlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embittlement
> >         - **Freeze** layers 1 · cascade Mutators yes · apply After Damage yes · lasts 0.6s
> >           - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >         - **Bonus damage (Ceramic)** +3 damage vs Ceramic
> >     - **Projectile (BaseProjectile)** pierce 300
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 8 · cascade Mutators yes · apply After Damage yes · lasts 3s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >       - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> > - **SlowBloonsZone** zone Radius 35 · speed Scale 0.4 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs
> > - **SlowBloonsZone (SlowMoabs)** zone Radius 35 · speed Scale 0.7 · radius Offset 5 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
> > - **Ability (Absolute Zero)** cooldown 25s
> >   - **Activates attack** lasts 0.5s
> >     - **Attack (Snowstorm)** camo ✓ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 99,999s
> >         - **Projectile (SnowstormProjectile)** pierce ∞
> >           - **Lifetime** lasts 0.05s
> >           - **Freeze** layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
> >             - **Damage** damage 1 · pops all types · ignore Immunity Destroy yes
> >           - **Damage** damage 1 · pops all types · ignore Immunity Destroy yes
> >           - **AddHeatToBloon** heat Amount -6000
> >           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> >   - **ActivateRateSupportZone** range ∞ · rate Modifier 0.6667 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
> >     - **FilterInBaseTowerId** base Ids IceMonkey

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Larger Radius · $150
> ![[BTD6 Ice Monkey 0-0-1.png|100]]
> *Larger freeze area.*
> E $130 · H $160 · I $180 · XP 160 · total $550
>
> **Changes**
> - range +7 (20→27)
> - LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)
> - LinkProjectileRadiusToTowerRange: display Radius +7 (20→27)
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 27
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 27 · display Radius 27
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 2 · Re-Freeze · $200
> ![[BTD6 Ice Monkey 0-0-2.png|100]]
> *Can re-freeze Bloons that are already frozen.*
> E $170 · H $215 · I $240 · XP 500 · total $750
>
> **Changes**
> - none in the model (visual, or only with a crosspath)
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 27
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 27 · display Radius 27
> >   - **Projectile (BaseProjectile)** pierce 40
> >     - **FilterOutTag** tag Moabs
> >     - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Lifetime** lasts 0.05s
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >     - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 2.4s
> >     - **Projectile (BaseProjectile)** pierce 40
> >       - **FilterOutTag** tag Moabs
> >       - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Lifetime** lasts 0.05s
> >         - **FilterOutTag** tag Moabs
> >         - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >       - **Freeze** layers 2 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >         - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >       - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.5
> >     - **FilterOutTag** tag Moabs

> [!info]- 3 · Cryo Cannon · $1,900
> ![[BTD6 Ice Monkey 0-0-3.png|100]]
> *Rapidly shoots smaller ice bombs over longer range.*
> E $1,615 · H $2,050 · I $2,280 · XP 2,500 · total $2,650
>
> **Changes**
> - range +19 (27→46)
> - new SwitchTargetSupplierOnUpgrade: target Supplier Name First
> - cooldown -50% (2.4→1.2s)
> - new Projectile (Cryo): max pierce 1 · pierce 1
> - new Travel: speed 300 · lasts 0.2s
> - new Projectile (BaseProjectile): pierce 40
> - new FilterOutTag: tag Moabs
> - new FilterOveridingMutatedTarget: mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 1
> - new Lifetime: lasts 0.05s
> - new Freeze: layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> - new Damage: damage 1 · max damage -1 · can't damage Lead, White
> - loses LinkProjectileRadiusToTowerRange
> - loses Projectile (BaseProjectile)
> - loses FilterOutTag
> - loses FilterOveridingMutatedTarget
> - loses FilterBloonIfDamageType
> - loses Lifetime
> - loses Freeze
> - loses Damage
> - loses FreezeModifierForTags
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 46
> > - **SwitchTargetSupplierOnUpgrade** target Supplier Name First
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile (Cryo)** max pierce 1 · pierce 1
> >       - **Travel** speed 300 · lasts 0.2s
> >         - **Projectile (BaseProjectile)** pierce 40
> >           - **FilterOutTag** tag Moabs
> >           - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Lifetime** lasts 0.05s
> >             - **FilterOutTag** tag Moabs
> >             - **FilterOveridingMutatedTarget** mutation Overide Order SuperBrittle, Embrilttlement · highest Priority Mutation Id SuperBrittle · default Mutation Id Embrilttlement
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >             - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >           - **Damage** damage 1 · max damage -1 · can't damage Lead, White
> >     - **FilterOutTag** tag Moabs

> [!info]- 4 · Icicles · $2,750
> ![[BTD6 Ice Monkey 0-0-4.png|100]]
> *Does bonus damage to MOAB-Class Bloons. Frozen Bloons grow sharp icicles that can pop Bloons that touch them.*
> E $2,340 · H $2,970 · I $3,300 · XP 9,000 · total $5,400
>
> **Changes**
> - cooldown -38% (1.2→0.75s)
> - damage +1 (1→2)
> - new Applies to bloon: layers ∞ · lasts 1.5s · chance 0.25
> - new Projectile (Icicle): max pierce 6 · pierce 6
> - new FilterMutatedTarget: mutation Ids Ice, AbsoluteZero
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 5
> - new Damage: damage 6 · max damage 6 · can't damage Lead
> - new Lifetime: lasts ∞s
> - new ClearHitBloons: every 0.2
> - new RemoveMutatorsFromBloon: mutator Id List Ice:Icicles
> - new SlowModifierForTag (nomoabslow): tag Moabs · slow Id Ice · slow Multiplier 1 · reset To Unmodified yes
> - new SlowModifierForTag (nomoabperma): tag Moabs · slow Id Permafrost · slow Multiplier 1 · reset To Unmodified yes
> - new Bonus damage (Moabs): +8 damage vs Moabs
> - new AddHeatToBloon: heat Amount -50
> - loses SwitchTargetSupplierOnUpgrade
> - loses FilterOutTag
> - loses FilterOveridingMutatedTarget
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 46
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.75s
> >     - **Projectile (Cryo)** max pierce 1 · pierce 1
> >       - **Travel** speed 300 · lasts 0.2s
> >         - **Projectile (BaseProjectile)** pierce 40
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Lifetime** lasts 0.05s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Freeze** layers 3 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >             - **Damage** damage 2 · max damage -1 · can't damage Lead, White
> >           - **Damage** damage 2 · max damage -1 · can't damage Lead, White
> >           - **Applies to bloon** layers ∞ · lasts 1.5s · chance 0.25
> >               - **Projectile (Icicle)** max pierce 6 · pierce 6
> >                 - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
> >                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
> >                 - **Damage** damage 6 · max damage 6 · can't damage Lead
> >                 - **Lifetime** lasts ∞s
> >                   - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
> >                   - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
> >                 - **ClearHitBloons** every 0.2
> >           - **RemoveMutatorsFromBloon** mutator Id List Ice:Icicles
> >           - **SlowModifierForTag (nomoabslow)** tag Moabs · slow Id Ice · slow Multiplier 1 · reset To Unmodified yes
> >           - **SlowModifierForTag (nomoabperma)** tag Moabs · slow Id Permafrost · slow Multiplier 1 · reset To Unmodified yes
> >           - **Bonus damage (Moabs)** +8 damage vs Moabs
> >           - **AddHeatToBloon** heat Amount -50

> [!info]- 5 · Icicle Impale · $30,000
> ![[BTD6 Ice Monkey 0-0-5.png|100]]
> *Shoots huge icicle spikes that do huge damage to MOAB-Class Bloons and freezes them.*
> E $25,500 · H $32,400 · I $36,000 · XP 30,000 · total $35,400
>
> **Changes**
> - Freeze: can Freeze Moabs yes
> - can't damage Lead
> - new AddHeatToBloon: heat Amount -10
> - new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> - new SlowModifierForTag (MoabPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> - Bonus damage (Moabs): +48 damage vs Moabs (was +8)
> - AddHeatToBloon: heat Amount −450 (-50→-500)
> - loses SlowModifierForTag (nomoabslow)
> - loses SlowModifierForTag (nomoabperma)
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 46
> > - **FreezeNearbyWater** area Height Offset 1
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.75s
> >     - **Projectile (Cryo)** max pierce 1 · pierce 1
> >       - **Travel** speed 300 · lasts 0.2s
> >         - **Projectile (BaseProjectile)** pierce 40
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Lifetime** lasts 0.05s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 1
> >           - **Freeze** layers 3 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 1.5s
> >             - **Damage** damage 2 · max damage -1 · can't damage Lead
> >           - **Damage** damage 2 · max damage -1 · can't damage Lead
> >           - **Applies to bloon** layers ∞ · lasts 1.5s · chance 0.25
> >               - **Projectile (Icicle)** max pierce 6 · pierce 6
> >                 - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
> >                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
> >                 - **Damage** damage 6 · max damage 6 · can't damage Lead
> >                 - **Lifetime** lasts ∞s
> >                   - **FilterMutatedTarget** mutation Ids Ice, AbsoluteZero
> >                   - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 5
> >                 - **ClearHitBloons** every 0.2
> >                 - **AddHeatToBloon** heat Amount -10
> >           - **RemoveMutatorsFromBloon** mutator Id List Ice:Icicles
> >           - **SlowModifierForTag (RegularBloonPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> >           - **SlowModifierForTag (MoabPermafrost)** tag Moabs · slow Id Permafrost · slow Multiplier 0.75 · prevent Mutation yes
> >           - **Bonus damage (Moabs)** +48 damage vs Moabs
> >           - **AddHeatToBloon** heat Amount -500

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Permafrost → Cold Snap → Ice Shards → Embrittlement → Super Brittle

| Tier | + Enhanced Freeze (x-1-0) | + Deep Freeze (x-2-0) | + Larger Radius (x-0-1) | + Re-Freeze (x-0-2) |
|---|---|---|---|---|
| **1** Permafrost | Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (2→3)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>Slow: layers +1 (2→3)<br>cooldown -25% (2.4→1.8s) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **2** Cold Snap | Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (2→3)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>Slow: layers +1 (2→3)<br>cooldown -25% (2.4→1.8s) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **3** Ice Shards | Applies to bloon: lifespan +0.25 (1.5→1.75)<br>Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Slow: layers +1 (2→3)<br>Applies to bloon: layers +1 (2→3)<br>Applies to bloon: lifespan +0.7 (1.5→2.2)<br>Freeze: layers +1 (2→3)<br>*… +2 more, see below* | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **4** Embrittlement | Applies to bloon: lifespan +0.25 (1.5→1.75)<br>Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Slow: layers +1 (3→4)<br>Applies to bloon: layers +1 (3→4)<br>Applies to bloon: lifespan +0.7 (1.5→2.2)<br>RemoveDamageTypeModifier: layers +1 (3→4)<br>*… +4 more, see below* | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **5** Super Brittle | Applies to bloon: lifespan +0.25 (1.5→1.75)<br>Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (1.56→1.17s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Slow: layers +1 (6→7)<br>Applies to bloon: layers +1 (6→7)<br>Applies to bloon: lifespan +0.7 (1.5→2.2)<br>RemoveDamageTypeModifier: layers +1 (6→7)<br>*… +4 more, see below* | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (25→32)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |

> [!abstract]- All changes of the long crosspaths · path 1
> **3-2-0** vs 3-0-0
> - Projectile (BaseProjectile): pierce +5 (40→45)
> - Slow: layers +1 (2→3)
> - Applies to bloon: layers +1 (2→3)
> - Applies to bloon: lifespan +0.7 (1.5→2.2)
> - Freeze: layers +1 (2→3)
> - Freeze: lifespan +0.7 (1.5→2.2)
> - cooldown -25% (2.4→1.8s)
>
> **4-2-0** vs 4-0-0
> - Projectile (BaseProjectile): pierce +5 (40→45)
> - Slow: layers +1 (3→4)
> - Applies to bloon: layers +1 (3→4)
> - Applies to bloon: lifespan +0.7 (1.5→2.2)
> - RemoveDamageTypeModifier: layers +1 (3→4)
> - Freeze: layers +1 (3→4)
> - Freeze: lifespan +0.7 (1.5→2.2)
> - AddBonusDamagePerHitToBloon: layers +1 (3→4)
> - cooldown -25% (2.4→1.8s)
>
> **5-2-0** vs 5-0-0
> - Projectile (BaseProjectile): pierce +5 (40→45)
> - Slow: layers +1 (6→7)
> - Applies to bloon: layers +1 (6→7)
> - Applies to bloon: lifespan +0.7 (1.5→2.2)
> - RemoveDamageTypeModifier: layers +1 (6→7)
> - Freeze: layers +1 (6→7)
> - Freeze: lifespan +0.7 (1.5→2.2)
> - AddBonusDamagePerHitToBloon: layers +1 (6→7)
> - cooldown -25% (1.56→1.17s)

### Path 2 · Enhanced Freeze → Deep Freeze → Arctic Wind → Snowstorm → Absolute Zero

| Tier | + Permafrost (1-x-0) | + Cold Snap (2-x-0) | + Larger Radius (0-x-1) | + Re-Freeze (0-x-2) |
|---|---|---|---|---|
| **1** Enhanced Freeze | new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | can't damage White<br>new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>camo ✓<br>loses FilterBloonIfDamageType | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **2** Deep Freeze | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | can't damage White<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>camo ✓<br>loses FilterBloonIfDamageType | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |
| **3** Arctic Wind | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | can't damage White<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>camo ✓<br>new FilterOutTag: tag Ice · disable When Support Mutator IDs false<br>loses FilterBloonIfDamageType<br>*… +2 more, see below* | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27)<br>SlowBloonsZone: zone Radius +7 (25→32) | range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (20→27)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27)<br>SlowBloonsZone: zone Radius +7 (25→32) |
| **4** Snowstorm | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>loses FilterOveridingMutatedTarget | can't damage White<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>camo ✓<br>new FilterOutTag: tag Ice · disable When Support Mutator IDs false<br>now pops all types<br>*… +4 more, see below* | range +7 (30→37)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (30→37)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27)<br>SlowBloonsZone: zone Radius +7 (35→42)<br>loses FilterOveridingMutatedTarget | range +7 (30→37)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (30→37)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27)<br>SlowBloonsZone: zone Radius +7 (35→42)<br>loses FilterOveridingMutatedTarget |
| **5** Absolute Zero | new Slow: layers 8 · cascade Mutators yes · lasts ∞s · multiplier 1<br>~~prevent Mutation yes~~<br>new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes<br>new SlowModifierForTag (MoabPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.75 | can't damage White<br>new Slow: layers 8 · cascade Mutators yes · lasts ∞s · multiplier 1<br>~~prevent Mutation yes~~<br>camo ✓<br>new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes<br>*… +2 more, see below* | range +7 (40→47)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (40→47)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) | range +7 (40→47)<br>LinkProjectileRadiusToTowerRange: base Tower Range +7 (40→47)<br>LinkProjectileRadiusToTowerRange: display Radius +7 (20→27) |

> [!abstract]- All changes of the long crosspaths · path 2
> **2-3-0** vs 0-3-0
> - can't damage White
> - new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> - camo ✓
> - new FilterOutTag: tag Ice · disable When Support Mutator IDs false
> - loses FilterBloonIfDamageType
> - loses FilterOutTag (ArcticWindZoneBloon)
> - loses FilterOutTag (ArcticWindZoneBloon) #2
>
> **2-4-0** vs 0-4-0
> - can't damage White
> - new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5
> - camo ✓
> - new FilterOutTag: tag Ice · disable When Support Mutator IDs false
> - now pops all types
> - loses FilterOveridingMutatedTarget
> - loses FilterBloonIfDamageType
> - loses FilterOutTag (ArcticWindZoneBloon)
> - loses FilterOutTag (ArcticWindZoneBloon) #2
>
> **2-5-0** vs 0-5-0
> - can't damage White
> - new Slow: layers 8 · cascade Mutators yes · lasts ∞s · multiplier 1
> - ~~prevent Mutation yes~~
> - camo ✓
> - new SlowModifierForTag (RegularBloonPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.5 · make Not Tag yes
> - new SlowModifierForTag (MoabPermafrost): tag Moabs · slow Id Permafrost · slow Multiplier 0.75
> - loses FilterBloonIfDamageType

### Path 3 · Larger Radius → Re-Freeze → Cryo Cannon → Icicles → Icicle Impale

| Tier | + Permafrost (1-0-x) | + Cold Snap (2-0-x) | + Enhanced Freeze (0-1-x) | + Deep Freeze (0-2-x) |
|---|---|---|---|---|
| **1** Larger Radius | new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>can't damage White<br>camo ✓<br>loses FilterBloonIfDamageType | Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (2→3)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>cooldown -25% (2.4→1.8s) |
| **2** Re-Freeze | new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | new Slow: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>can't damage White<br>camo ✓<br>loses FilterBloonIfDamageType | Freeze: lifespan +0.25 (1.5→1.75)<br>cooldown -25% (2.4→1.8s) | Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (2→3)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>cooldown -25% (2.4→1.8s) |
| **3** Cryo Cannon | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | camo ✓<br>can't damage White<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>loses FilterBloonIfDamageType | cooldown -25% (1.2→0.9s)<br>Freeze: lifespan +0.25 (1.5→1.75) | cooldown -25% (1.2→0.9s)<br>Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (3→4)<br>Freeze: lifespan +0.7 (1.5→2.2) |
| **4** Icicles | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5 | camo ✓<br>can't damage White<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 0.5<br>now pops all types<br>loses FilterBloonIfDamageType | cooldown -25% (0.75→0.5625s)<br>Freeze: lifespan +0.25 (1.5→1.75)<br>Applies to bloon: lifespan +0.25 (1.5→1.75) | cooldown -25% (0.75→0.5625s)<br>Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (3→4)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>Applies to bloon: lifespan +0.7 (1.5→2.2) |
| **5** Icicle Impale | new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1 | camo ✓<br>now pops all types<br>new Slow: layers 3 · cascade Mutators yes · lasts ∞s · multiplier 1<br>loses FilterBloonIfDamageType | cooldown -25% (0.75→0.5625s)<br>Freeze: lifespan +0.25 (1.5→1.75)<br>Applies to bloon: lifespan +0.25 (1.5→1.75) | cooldown -25% (0.75→0.5625s)<br>Projectile (BaseProjectile): pierce +5 (40→45)<br>Freeze: layers +1 (3→4)<br>Freeze: lifespan +0.7 (1.5→2.2)<br>Applies to bloon: lifespan +0.7 (1.5→2.2) |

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
>     - **Damage** damage 5 · max damage -1 · pops all types
>     - **Applies to bloon** layers 6 · lasts 1.5s
>       - **EmitOnPop** pierce Override -1 · ignore Same Frame Degrade yes
>         - **Projectile (Shard)** max pierce 3 · pierce 3
>           - **Damage** damage 5 · max damage -1 · can't damage Lead
>           - **Travel** speed 250 · lasts 0.16s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>         - **Emission** spread 360° · count 6
>     - **RemoveDamageTypeModifier** lasts 3s · layers 6 · bloon Properties To Remove 17
>     - **Freeze** layers 6 · cascade Mutators yes · apply After Damage yes · lasts 1.5s
>       - **Damage** damage 5 · max damage -1 · pops all types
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
>           - **Damage** damage 600 · pops all types
>           - **Bonus damage (Boss)** +6000 damage vs Boss
>           - **Applies to bloon** layers ∞ · lasts 1.5s
>               - **Projectile (Icicle)** pierce ∞
>                 - **FilterMutatedTarget** mutation Ids Icicles
>                 - **Damage** damage 10 · pops all types
>                 - **Bonus damage (Moabs)** +40 damage vs Moabs
>                 - **Bonus damage (Boss)** +300 damage vs Boss · apply Over Max Damage yes
>                 - **Lifetime** lasts ∞s
>                   - **FilterMutatedTarget** mutation Ids Icicles
>                 - **ClearHitBloons** every 0.2
>           - **AddHeatToBloon** heat Amount -600
>           - **Freeze** layers 6 · can Freeze Moabs yes · cascade Mutators yes · lasts 10s
>             - **Damage** damage 600 · pops all types
>           - **Lifetime** lasts 0.05s
>         - **LineProjectileEmission** use Tower Rotation yes · end Projectile Shares Pierce yes
>           - **Projectile (BeamHitProjectile)** pierce 500
>             - **Damage** damage 600 · pops all types
>             - **Bonus damage (Boss)** +6000 damage vs Boss
>             - **Applies to bloon** layers ∞ · lasts 1.5s
>                 - **Projectile (Icicle)** pierce ∞
>                   - **FilterMutatedTarget** mutation Ids Icicles
>                   - **Damage** damage 10 · pops all types
>                   - **Bonus damage (Moabs)** +40 damage vs Moabs
>                   - **Bonus damage (Boss)** +300 damage vs Boss · apply Over Max Damage yes
>                   - **Lifetime** lasts ∞s
>                     - **FilterMutatedTarget** mutation Ids Icicles
>                   - **ClearHitBloons** every 0.2
>             - **AddHeatToBloon** heat Amount -600
>             - **Freeze** layers 6 · can Freeze Moabs yes · cascade Mutators yes · lasts 10s
>               - **Damage** damage 600 · pops all types
>             - **Lifetime** lasts 0.05s
>       - **Splits into #2** fraction 1
>         - **Projectile (ShardSpawnerSpawner)** pierce ∞ · cant Create Sub Projectiles yes
>           - **Travel** speed 150 · lasts 4s
>           - **CreateProjectileOnInterval** target Type 0 · is Buffed By Rate yes
>             - **Projectile (ShardSpawner)** pierce ∞
>               - **Lifetime** lasts 0.5s
>                 - **Projectile (Shard)** pierce 25
>                   - **Damage** damage 25 · max damage -1 · pops all types
>                   - **Bonus damage (Moabs)** +50 damage vs Moabs
>                   - **Bonus damage (Boss)** +125 damage vs Boss
>                   - **TravelStraitSlowdown** speed 350 · lasts 0.1143s · slowdown Speed 35 · min Speed 50 · max Distance 40.83
>                   - **AddHeatToBloon** heat Amount -60
>                 - **Emission** spread 360° · offset 45 · count 6
>       - **Lifetime** lasts 0.05s
>     - **AlternateProjectile** every 5
>       - **Projectile (SnowstormProjectile)** pierce ∞
>         - **Damage** damage 10 · pops all types
>         - **Lifetime** lasts 0.05s
>         - **Freeze** layers 8 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 10s
>           - **Damage** damage 10 · pops all types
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
