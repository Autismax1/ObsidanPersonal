---
tags:
  - btd6/hero
cost: 650
cost_hard: 700
xp_scale: 1
range: 43
damage: 2
pierce: 4
cooldown: 1.35
camo: false
role: "Forest Guardian"
---

# Obyn Greenfoot

[[Bloons TD 6]] › [[Heroes]] · **Forest Guardian** · game data v57.4

> [!summary] At a glance
> *Commanding powers of nature, Obyn can shoot through solid obstacles with his spirit wolf attack.*
> **Cost** **$650** · E $555 · H $700 · I $780 · **XP to level 20** 213,560 (×1 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 43 · **Damage** 2 · **Pierce** 4 · **Cooldown** 1.35s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 43
- **Attack (Attack_MainAttack)** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 1.35s
    - **Projectile (BaseProjectile)** pierce 4
      - **Damage** damage 2 · can't damage Purple
      - **Travel** speed 130 · lasts 1.4s
      - **Seeking** distance 182 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Sends wolf spirits to attack the Bloons. |
| 2 | 180 | Nature's Wrath - all Druids and Skywardens in range get +1 pierce. |
| 3 | 640 | Brambles: Creates a spiked bush on the track that can pop 50 Bloons. Lasts multiple rounds if not destroyed. |
| 4 | 1,640 | Every 18 seconds creates a totem that slows all Bloons near the totem by 30%. Less effective vs MOAB-class Bloons. |
| 5 | 3,500 | Increased attack speed. Druids of the Jungle and Wind Weaver Skywardens have increased range. Grants bonus cash generation to Druids. |
| 6 | 6,780 | Increased popping power and projectiles move faster. |
| 7 | 11,960 | Brambles can pop 100 Bloons. |
| 8 | 20,280 | Nature's ward totems slow Bloons 40%. All Druids and Skywardens in range get Camo detection. |
| 9 | 29,660 | Obyn deals more damage. Druids of the Storm create larger storms more frequently, and Galvanic Conduit Skywardens have larger blast radius. |
| 10 | 43,280 | Wall of Trees: Summons a wall of trees across the track that destroy all Bloons that enter. When full, the trees burst into money. |
| 11 | 59,660 | Nature's Clarity - all Magic Monkeys in range get +5 range and +2 pierce. Druids and Skywardens get an additional +1 pierce. |
| 12 | 74,060 | Increased attack speed and Magic Monkeys cooldowns reduced by 5%. |
| 13 | 90,710 | Further increased popping power and projectile speed. |
| 14 | 105,650 | Attack pops extra layers. |
| 15 | 122,030 | Nature's Ward slows Bloons by 60%, and has reduced cooldown. |
| 16 | 139,850 | Brambles pop 500 Bloons each and can damage all Bloon types. |
| 17 | 159,110 | Increased attack speed. |
| 18 | 179,810 | Improved Wrath - all Druid of Wrath pops start each round at 200. Coldchain Skywardens can shatter even stronger frozen Bloons. |
| 19 | 196,280 | Attack pops extra layers. |
| 20 | 213,560 | Wall of Trees can hold a lot more Bloons, and has shorter cooldown. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Nature's Wrath - all Druids and Skywardens in range get +1 pierce.*

- new **Pierce buff**: pierce 1
- new **Pierce buff › FilterInBaseTowerId**: base Ids Druid, Skywarden

### Level 3
*Brambles: Creates a spiked bush on the track that can pop 50 Bloons. Lasts multiple rounds if not destroyed.*

- new **Ability (Brambles)**: cooldown 30s
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack)**: camo ✗ · range 43 · attack Through Walls yes
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon**: fire Between Rounds yes · cooldown 99999s
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile**: pierce 50
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile › Lifetime**: rounds 5 · use Round Time yes · lasts 120s
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile › ClearHitBloons**: every 0.001
- new **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › TargetTrackOrDefault**: use Tower Range yes

### Level 4
*Every 18 seconds creates a totem that slows all Bloons near the totem by 30%. Less effective vs MOAB-class Bloons.*

- new **Attack (TotemSpawner_TotemAttack)**: camo ✓ · attack Through Walls yes
- new **Attack (TotemSpawner_TotemAttack) › Weapon**: cooldown 18s
- new **Attack (TotemSpawner_TotemAttack) › Weapon › Projectile**: pierce 1
- new **Attack (TotemSpawner_TotemAttack) › Weapon › Projectile › CreateTower**: position At Target yes
- new **Attack (TotemSpawner_TotemAttack) › Weapon › Projectile › CreateTower › Tower (NaturesWardTotem)**: tower NaturesWardTotem
- new **Attack (TotemSpawner_TotemAttack) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Attack (TotemSpawner_TotemAttack) › Weapon › SubTowerFilter**: base Sub Tower Id NaturesWardTotem · base Sub Tower Ids NaturesWardTotem · max Number Of Sub Towers 5
- new **Attack (TotemSpawner_TotemAttack) › TargetTrack**: only Target Paths With Bloons yes

### Level 5
*Increased attack speed. Druids of the Jungle and Wind Weaver Skywardens have increased range. Grants bonus cash generation to Druids.*

- new **ObynGlobalSupport**: dotj Range Multiplier 0.4 · mutator Id Range ObynGlobalRange · mutator Id Projectile Radius ObynGlobalProjectileRadius · mutator Id Moab Damage ObynGlobalMoabDamage · mutator Id Cooldown Multiplier ObynGlobalCooldown
- **Attack (Attack_MainAttack) › Weapon**: cooldown 1.35s → cooldown 1.1s
- new **MonkeyCityIncomeSupport**: unique Mutator Id ObynIncomeSupportMutator · income Modifier 1.5
- new **MonkeyCityIncomeSupport › FilterInBaseTowerId**: base Ids Druid, Skywarden

### Level 6
*Increased popping power and projectiles move faster.*

- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile)**: pierce 4 → pierce 9
- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Travel**: speed 130 → speed 162.5
- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Seeking**: distance 182 → distance 227.5

### Level 7
*Brambles can pop 100 Bloons.*

- **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile**: pierce 50 → pierce 100

### Level 8
*Nature's ward totems slow Bloons 40%. All Druids and Skywardens in range get Camo detection.*

- new **Camo detection buff › FilterInBaseTowerId**: base Ids Druid, Skywarden

### Level 9
*Obyn deals more damage. Druids of the Storm create larger storms more frequently, and Galvanic Conduit Skywardens have larger blast radius.*

- **ObynGlobalSupport**: dots Projectile Radius 1.2 · tornado Attack Cooldown Reduction 0.85 · mutator Id Tornado Rate Multiplier ObynGlobalTornadoRate
- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Damage**: damage 2 → damage 4

### Level 10
*Wall of Trees: Summons a wall of trees across the track that destroy all Bloons that enter. When full, the trees burst into money.*

- new **Ability (Wall of Trees)**: cooldown 90s
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack)**: camo ✓ · range 43 · attack Through Walls yes
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon**: cooldown 99999s
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable)**: pierce ∞
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › FilterOutTag (Collidable)**: tag Bad
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › FilterOutTag (Collidable) #2**: tag Zomg
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › FilterOutTag (Collidable) #3**: tag Miniboss
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › Filter › FilterOutTag (Collidable)**: tag Bad
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › Filter › FilterOutTag (Collidable) #2**: tag Zomg
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › Filter › FilterOutTag (Collidable) #3**: tag Miniboss
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees**: rbe Capacity 2500 · rbe Cash Multiplier 2 · animation State Spawn In 2 · only Damage Last Bloon yes
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full)**: pierce ∞
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full) › Pickup**: collect Radius 50
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full) › Cash**: min $300 · max $300 · is Doubleable yes · emitted By Cash Earned Multiplier 1
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full) › Lifetime**: rounds ∞ · lasts 60s
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full) › FollowPath**: path 0, 0, 0, 0, 45.12, 0 · ease Path 0, 0, 0, 10.83, -1.448, 0, 20.92, -3.14, 0, 30.31, -5.066, 0, 39.02, -7.219, 0, 47.07, -9.591, 0, 54.49, -12.17, 0, 61.31, -14.96, 0, 67.55, -17.94, 0, 73.24, -21.1, 0, 78.4, -24.45, 0, 83.07, -27.96, 0, 87.25, -31.64, 0, 91, -35.47, 0, 94.32, -39.45, 0, 97.24, -43.56, 0, 99.79, -47.81, 0, 102, -52.17, 0, 103.9, -56.65, 0, 105.5, -61.24, 0, 106.8, -65.92, 0, 107.9, -70.69, 0, 108.8, -75.55, 0, 109.5, -80.47, 0, 110, -85.46, 0, 110.4, -90.51, 0, 110.7, -95.61, 0, 110.9, -100.7, 0, 111, -105.9, 0, 111.1, -111.1, 0 · speed 100
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Projectile (Full) › ProjectileHeight**: height Ease 0, 0, 0, 0, 1.344, 3.304, 0, 2.785, 6.39, 0, 4.314, 9.257, 0, 5.921, 11.9, 0, 7.597, 14.33, 0, 9.334, 16.53, 0, 11.12, 18.52, 0, 12.95, 20.28, 0, 14.81, 21.82, 0, 16.7, 23.13, 0, 18.6, 24.22, 0, 20.51, 25.09, 0, 22.42, 25.73, 0, 24.31, 26.15, 0, 26.19, 26.34, 0, 28.03, 26.31, 0, 29.83, 26.05, 0, 31.59, 25.56, 0, 33.28, 24.84, 0, 34.91, 23.89, 0, 36.47, 22.72, 0, 37.94, 21.31, 0, 39.32, 19.68, 0, 40.6, 17.81, 0, 41.76, 15.71, 0, 42.8, 13.38, 0, 43.72, 10.82, 0, 44.49, 8.028, 0, 45.12, 5
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees › Emission**: spread 360° · count 10
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › Lifetime**: rounds ∞ · lasts ∞s
- new **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › LimitProjectile**: projectile Id Collidable · limit 1 · limit By Destroyed Prior Projectile yes

### Level 11
*Nature's Clarity - all Magic Monkeys in range get +5 range and +2 pierce. Druids and Skywardens get an additional +1 pierce.*

- new **Pierce buff (NaturesWrath_Druid)**: pierce 1
- new **Pierce buff (NaturesWrath_Druid) › FilterInBaseTowerId**: base Ids Druid, Skywarden
- new **Pierce buff (NaturesWrathAllMagic_NaturesWrathAll)**: pierce 2
- new **Pierce buff (NaturesWrathAllMagic_NaturesWrathAll) › FilterInSet**: tower Sets 4
- new **Range buff**: additive 5
- new **Range buff › FilterInSet**: tower Sets 4
- removed **Pierce buff**
- removed **Pierce buff › FilterInBaseTowerId**

### Level 12
*Increased attack speed and Magic Monkeys cooldowns reduced by 5%.*

- **ObynGlobalSupport**: mm Ability Cooldown Multiplier 0.05
- **Attack (Attack_MainAttack) › Weapon**: cooldown 1.1s → cooldown 0.8s

### Level 13
*Further increased popping power and projectile speed.*

- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile)**: pierce 9 → pierce 14
- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Travel**: speed 162.5 → speed 203.1
- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Seeking**: distance 227.5 → distance 284.4

### Level 14
*Attack pops extra layers.*

- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Damage**: damage 4 → damage 6

### Level 15
*Nature's Ward slows Bloons by 60%, and has reduced cooldown.*

- **Attack (TotemSpawner_TotemAttack) › Weapon**: cooldown 18s → cooldown 12s

### Level 16
*Brambles pop 500 Bloons each and can damage all Bloon types.*

- **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile**: pierce 100 → pierce 500
- **Ability (Brambles) › Activates attack › Attack (Attack_BramblesAttack) › Weapon › Projectile › Damage**: ~~can't damage Lead, Frozen~~

### Level 17
*Increased attack speed.*

- **Attack (Attack_MainAttack) › Weapon**: cooldown 0.8s → cooldown 0.5s

### Level 18
*Improved Wrath - all Druid of Wrath pops start each round at 200. Coldchain Skywardens can shatter even stronger frozen Bloons.*

- new **DruidOfWrathBuff**: new Pop Count 200
- new **ColdChainBuff**: bloon Types Blue, Green, Yellow, Pink, Black, White, Purple, Lead, Zebra

### Level 19
*Attack pops extra layers.*

- **Attack (Attack_MainAttack) › Weapon › Projectile (BaseProjectile) › Damage**: damage 6 → damage 8

### Level 20
*Wall of Trees can hold a lot more Bloons, and has shorter cooldown.*

- **Ability (Wall of Trees)**: cooldown 90s → cooldown 75s
- **Ability (Wall of Trees) › Activates attack › Attack (Attack_TreesAttack) › Weapon › Projectile (Collidable) › WallOfTrees**: rbe Capacity 2500 → rbe Capacity 7500

> [!abstract]- Full stats at level 20
> - **Tower** range 43
> - **ObynGlobalSupport** dotj Range Multiplier 0.4 · dots Projectile Radius 1.2 · tornado Attack Cooldown Reduction 0.85 · mm Ability Cooldown Multiplier 0.05 · mutator Id Range ObynGlobalRange · mutator Id Projectile Radius ObynGlobalProjectileRadius · mutator Id Moab Damage ObynGlobalMoabDamage · mutator Id Cooldown Multiplier ObynGlobalCooldown · mutator Id Tornado Rate Multiplier ObynGlobalTornadoRate
> - **Attack (Attack_MainAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.5s
>     - **Projectile (BaseProjectile)** pierce 14
>       - **Damage** damage 8 · can't damage Purple
>       - **Travel** speed 203.1 · lasts 1.4s
>       - **Seeking** distance 284.4 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
> - **Ability (Brambles)** cooldown 30s
>     - **Attack (Attack_BramblesAttack)** camo ✗ · range 43 · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 99999s
>         - **Projectile** pierce 500
>           - **Damage** damage 1
>           - **Lifetime** rounds 5 · use Round Time yes · lasts 120s
>           - **ClearHitBloons** every 0.001
>       - **TargetTrackOrDefault** use Tower Range yes
> - **Ability (Wall of Trees)** cooldown 75s
>     - **Attack (Attack_TreesAttack)** camo ✓ · range 43 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (Collidable)** pierce ∞
>           - **FilterOutTag (Collidable)** tag Bad
>           - **FilterOutTag (Collidable) #2** tag Zomg
>           - **FilterOutTag (Collidable) #3** tag Miniboss
>             - **FilterOutTag (Collidable)** tag Bad
>             - **FilterOutTag (Collidable) #2** tag Zomg
>             - **FilterOutTag (Collidable) #3** tag Miniboss
>           - **WallOfTrees** rbe Capacity 7500 · rbe Cash Multiplier 2 · animation State Spawn In 2 · only Damage Last Bloon yes
>             - **Projectile (Full)** pierce ∞
>               - **Pickup** collect Radius 50
>               - **Cash** min $300 · max $300 · is Doubleable yes · emitted By Cash Earned Multiplier 1
>               - **Lifetime** rounds ∞ · lasts 60s
>               - **FollowPath** path 0, 0, 0, 0, 45.12, 0 · ease Path 0, 0, 0, 10.83, -1.448, 0, 20.92, -3.14, 0, 30.31, -5.066, 0, 39.02, -7.219, 0, 47.07, -9.591, 0, 54.49, -12.17, 0, 61.31, -14.96, 0, 67.55, -17.94, 0, 73.24, -21.1, 0, 78.4, -24.45, 0, 83.07, -27.96, 0, 87.25, -31.64, 0, 91, -35.47, 0, 94.32, -39.45, 0, 97.24, -43.56, 0, 99.79, -47.81, 0, 102, -52.17, 0, 103.9, -56.65, 0, 105.5, -61.24, 0, 106.8, -65.92, 0, 107.9, -70.69, 0, 108.8, -75.55, 0, 109.5, -80.47, 0, 110, -85.46, 0, 110.4, -90.51, 0, 110.7, -95.61, 0, 110.9, -100.7, 0, 111, -105.9, 0, 111.1, -111.1, 0 · speed 100
>               - **ProjectileHeight** height Ease 0, 0, 0, 0, 1.344, 3.304, 0, 2.785, 6.39, 0, 4.314, 9.257, 0, 5.921, 11.9, 0, 7.597, 14.33, 0, 9.334, 16.53, 0, 11.12, 18.52, 0, 12.95, 20.28, 0, 14.81, 21.82, 0, 16.7, 23.13, 0, 18.6, 24.22, 0, 20.51, 25.09, 0, 22.42, 25.73, 0, 24.31, 26.15, 0, 26.19, 26.34, 0, 28.03, 26.31, 0, 29.83, 26.05, 0, 31.59, 25.56, 0, 33.28, 24.84, 0, 34.91, 23.89, 0, 36.47, 22.72, 0, 37.94, 21.31, 0, 39.32, 19.68, 0, 40.6, 17.81, 0, 41.76, 15.71, 0, 42.8, 13.38, 0, 43.72, 10.82, 0, 44.49, 8.028, 0, 45.12, 5
>             - **Emission** spread 360° · count 10
>           - **Lifetime** rounds ∞ · lasts ∞s
>         - **LimitProjectile** projectile Id Collidable · limit 1 · limit By Destroyed Prior Projectile yes
> - **Attack (TotemSpawner_TotemAttack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 12s
>     - **Projectile** pierce 1
>       - **CreateTower** position At Target yes
>         - **Tower (NaturesWardTotem)** tower NaturesWardTotem
>       - **Lifetime** lasts 0.05s
>     - **SubTowerFilter** base Sub Tower Id NaturesWardTotem · base Sub Tower Ids NaturesWardTotem · max Number Of Sub Towers 5
>   - **TargetTrack** only Target Paths With Bloons yes
> - **Pierce buff (NaturesWrath_Druid)** pierce 1
>   - **FilterInBaseTowerId** base Ids Druid, Skywarden
>   - **FilterInBaseTowerId** base Ids Druid, Skywarden
> - **MonkeyCityIncomeSupport** unique Mutator Id ObynIncomeSupportMutator · income Modifier 1.5
>   - **FilterInBaseTowerId** base Ids Druid, Skywarden
> - **Pierce buff (NaturesWrathAllMagic_NaturesWrathAll)** pierce 2
>   - **FilterInSet** tower Sets 4
> - **DruidOfWrathBuff** new Pop Count 200
> - **ColdChainBuff** bloon Types Blue, Green, Yellow, Pink, Black, White, Purple, Lead, Zebra
> - **Range buff** additive 5
>   - **FilterInSet** tower Sets 4
