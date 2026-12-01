---
tags:
  - btd6/hero
cost: 725
cost_hard: 785
xp_scale: 1
range: 38
damage: 1
pierce: 2
cooldown: 0.5
camo: false
role: "Pyromaniac"
---

# Gwendolin

[[Bloons TD 6]] › [[Heroes]] · **Pyromaniac** · game data v57.4

> [!summary] At a glance
> *Gwendolin believes there hasn't yet been a Bloon problem that can't be solved with fire. Lots of fire.*
> **Cost** **$725** · E $615 · H $785 · I $870 · **XP to level 20** 213,560 (×1 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 38 · **Damage** 1 · **Pierce** 2 · **Cooldown** 0.5s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 38
- **Attack** camo ✗
  - **Weapon** cooldown 0.5s
    - **Projectile (BaseProjectile)** pierce 2
      - **Damage** damage 1 · can't damage Purple
      - **Travel** speed 200 · lasts 1s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Blasts Bloons with fire from her pyro gun. |
| 2 | 180 | Slightly increased popping power per shot. |
| 3 | 640 | Cocktail of Fire: Hurls a flask of flammable liquid, burning Bloons that pass through the fire. |
| 4 | 1,640 | Heat it up - Every 40 attacks Gwendolin creates a powerful blast wave of fire that pops Bloons and adds fire to nearby Monkeys’ attacks. |
| 5 | 3,500 | Increased popping power. 10% improved attack speed and radius for Ring of Fire, Signal Flare and Dragon's Breath. |
| 6 | 6,780 | Attacks cause a burn effect on target Bloon. |
| 7 | 11,960 | Heat it up has increased radius, Cocktail of Fire is more effective. |
| 8 | 20,280 | Shoots 2 blasts of fire per shot. |
| 9 | 29,660 | Initial hit per blast pops 1 extra layer. Gains increased burn damage and duration for every level. |
| 10 | 43,280 | Firestorm: Sets the whole screen alight, burning all Bloons and granting the Heat It Up buff to all Monkeys. |
| 11 | 59,660 | Increased attack range, and Cocktail of Fire is more effective. |
| 12 | 74,060 | Increased attack speed and increases damage of Heat it Up. |
| 13 | 90,710 | Greatly increased popping power, plus projectiles move faster and last longer. |
| 14 | 105,650 | Cocktail of Fire does extra damage and sets MOAB class Bloons alight. |
| 15 | 122,030 | Increased attack speed and increases damage of Heat it Up. |
| 16 | 139,850 | Firestorm has increased duration and does more damage. Purple Bloons are no longer immune to Gwendolin's attacks. |
| 17 | 159,110 | Heat it up empowers affected Monkeys to pop 1 extra layer, and do +2 damage to Lead Bloons. |
| 18 | 179,810 | Increased attack speed and increases damage of Heat it Up. 20% improved attack speed and radius for Ring of Fire, Signal Flare and Dragon's Breath. |
| 19 | 196,280 | Shoots 3 blasts of fire per shot. |
| 20 | 213,560 | Firestorm does hugely increased damage. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Slightly increased popping power per shot.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 2 → pierce 3

### Level 3
*Cocktail of Fire: Hurls a flask of flammable liquid, burning Bloons that pass through the fire.*

- new **Ability (Cocktail of Fire)**: cooldown 30s
- new **Ability (Cocktail of Fire) › Activates attack**: lasts 1s
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall)**: camo ✓ · range 38 · attack Through Walls yes
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon**: cooldown 99999s
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into**: fraction 1
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash)**: pierce 20
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Lifetime**: rounds ∞ · use Round Time yes · lasts 12s
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › RefreshPierce**: every 0.2
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › ClearHitBloons**: every 0.2
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Damage**: damage 1 · can't damage Purple
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › TargetTrackOrDefault**: use Tower Range yes

### Level 4
*Heat it up - Every 40 attacks Gwendolin creates a powerful blast wave of fire that pops Bloons and adds fire to nearby Monkeys’ attacks.*

- new **Attack › Weapon › BonusProjectileAfterInterval**: every 40 · use Tower Position yes · cooldown 1.5s
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up)**: pierce 100
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Damage**: damage 3 · can't damage Purple
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › PierceUpTowers**: increase 1 · lasts 8s · use Tower Position yes
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › HeatItUpDamageBuff**: lasts 8s · use Tower Position yes

### Level 5
*Increased popping power. 10% improved attack speed and radius for Ring of Fire, Signal Flare and Dragon's Breath.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 3 → pierce 4
- new **PyrotechnicsSupport**: is Global yes · percent Increase 0.1

### Level 6
*Attacks cause a burn effect on target Bloon.*

- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: layers ∞ · lasts 3.05s · apply Only If Damaged yes · stack Count 1
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 1 · can't damage Purple · every 1.5 · is Fire Based yes

### Level 7
*Heat it up has increased radius, Cocktail of Fire is more effective.*

- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash)**: pierce 20 → pierce 40
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › RefreshPierce**: every 0.2 → every 0.1
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › ClearHitBloons**: every 0.2 → every 0.1

### Level 8
*Shoots 2 blasts of fire per shot.*

- new **Attack › Weapon › ParallelEmission**: spread Length 6 · count 2 · offset Start -3

### Level 9
*Initial hit per blast pops 1 extra layer. Gains increased burn damage and duration for every level.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 2
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 3.05s → lasts 4.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 1 → damage 2

### Level 10
*Firestorm: Sets the whole screen alight, burning all Bloons and granting the Heat It Up buff to all Monkeys.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 4.05s → lasts 5.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 2 → damage 3
- new **Ability (Firestorm)**: cooldown 60s
- new **Ability (Firestorm) › Activates attack › Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Firestorm) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile**: pierce ∞
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › FilterOutTag**: tag Moabs
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 5 · can't damage Purple
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Filter › FilterOutTag**: tag Moabs
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Applies to bloon**: layers ∞ · lasts 8.05s
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 2 · can't damage Purple · every 0.5 · is Fire Based yes
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › PierceUpTowers**: increase 1 · lasts 8s · use Tower Position yes
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › HeatItUpDamageBuff**: lasts 8s · use Tower Position yes
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon**: cooldown 99999s
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile**: pierce ∞
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Damage**: damage 20 · can't damage Purple
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Applies to bloon**: layers 1 · lasts 8.05s
- new **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Applies to bloon › Damage over time**: damage 15 · can't damage Purple · every 1 · is Fire Based yes

### Level 11
*Increased attack range, and Cocktail of Fire is more effective.*

- **Tower**: range 38 → range 41
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 5.05s → lasts 6.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 3 → damage 4
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall)**: range 38 → range 41
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash)**: pierce 40 → pierce 60

### Level 12
*Increased attack speed and increases damage of Heat it Up.*

- **Attack › Weapon**: cooldown 0.5s → cooldown 0.4s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 6.05s → lasts 7.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 4 → damage 5
- **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Damage**: damage 3 → damage 10

### Level 13
*Greatly increased popping power, plus projectiles move faster and last longer.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 4 → pierce 8
- **Attack › Weapon › Projectile (BaseProjectile) › Travel**: speed 200 → speed 250 · lasts 1s → lasts 1.25s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 7.05s → lasts 8.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 5 → damage 6

### Level 14
*Cocktail of Fire does extra damage and sets MOAB class Bloons alight.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 8.05s → lasts 9.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 6 → damage 7
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Damage**: damage 1 → damage 2
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Applies to bloon**: layers 1 · lasts 10.05s
- new **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Applies to bloon › DamageOverTimeForTag**: damage 5 · can't damage Purple · every 1 · is Fire Based yes · tag Moabs

### Level 15
*Increased attack speed and increases damage of Heat it Up.*

- **Attack › Weapon**: cooldown 0.4s → cooldown 0.3s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 9.05s → lasts 10.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 7 → damage 8
- **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Damage**: damage 10 → damage 20

### Level 16
*Firestorm has increased duration and does more damage. Purple Bloons are no longer immune to Gwendolin's attacks.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: ~~can't damage Purple~~
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 10.05s → lasts 11.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 8 → damage 9
- **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Damage**: ~~can't damage Purple~~
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Damage**: ~~can't damage Purple~~
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Applies to bloon › DamageOverTimeForTag**: ~~can't damage Purple~~ · ~~is Fire Based yes~~
- **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Damage**: ~~can't damage Purple~~
- **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Applies to bloon**: lasts 8.05s → lasts 10.05s
- **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 2 → damage 5
- **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Damage**: ~~can't damage Purple~~
- **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Applies to bloon**: lasts 8.05s → lasts 10.05s
- **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Applies to bloon › Damage over time**: damage 15 → damage 20

### Level 17
*Heat it up empowers affected Monkeys to pop 1 extra layer, and do +2 damage to Lead Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 11.05s → lasts 12.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 9 → damage 10
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › DamageUpTowers**: increase 1 · lasts 8s · use Tower Position yes
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › DamageUpTagTowers**: increase 2 · bloon Tag Lead, Ddt · bloon Tags Lead, Ddt · lasts 8s · use Tower Position yes
- new **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › DamageUpTagTowers › Bonus damage**: +2 damage vs Lead, Ddt
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › DamageUpTowers**: increase 1 · lasts 8s · use Tower Position yes
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › DamageUpTagTowers**: increase 2 · bloon Tag Lead, Ddt · bloon Tags Lead, Ddt · lasts 8s · use Tower Position yes
- new **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › DamageUpTagTowers › Bonus damage**: +2 damage vs Lead, Ddt

### Level 18
*Increased attack speed and increases damage of Heat it Up. 20% improved attack speed and radius for Ring of Fire, Signal Flare and Dragon's Breath.*

- **Attack › Weapon**: cooldown 0.3s → cooldown 0.15s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 12.05s → lasts 13.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 10 → damage 11
- **Attack › Weapon › BonusProjectileAfterInterval › Projectile (Heat It Up) › Damage**: damage 20 → damage 30
- **PyrotechnicsSupport**: percent Increase 0.1 → percent Increase 0.2

### Level 19
*Shoots 3 blasts of fire per shot.*

- **Attack › Weapon › ParallelEmission**: count 2 → count 3 · offset Start -3 → offset Start -6
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 13.05s → lasts 14.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 11 → damage 12

### Level 20
*Firestorm does hugely increased damage.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 14.05s → lasts 15.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 12 → damage 13
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Damage**: damage 2 → damage 5
- **Ability (Cocktail of Fire) › Activates attack › Attack (Wall) › Weapon › Projectile › Splits into › Projectile (FireSplash) › Applies to bloon › DamageOverTimeForTag**: damage 5 → damage 8
- **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 5 → damage 10
- **Ability (Firestorm) › Activates attack › Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 5 → damage 15
- **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Damage**: damage 20 → damage 50
- **Ability (Firestorm) › Activates attack › Attack (MOABAttack) › Weapon › Projectile › Applies to bloon › Damage over time**: damage 20 → damage 30

> [!abstract]- Full stats at level 20
> - **Tower** range 41
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.15s
>     - **ParallelEmission** spread Length 6 · count 3 · offset Start -6
>     - **Projectile (BaseProjectile)** pierce 8
>       - **Damage** damage 2
>       - **Travel** speed 250 · lasts 1.25s
>       - **Applies to bloon** layers ∞ · lasts 15.05s · apply Only If Damaged yes · stack Count 1
>         - **Damage over time** damage 13 · can't damage Purple · every 1.5 · is Fire Based yes
>     - **BonusProjectileAfterInterval** every 40 · use Tower Position yes · cooldown 1.5s
>       - **Projectile (Heat It Up)** pierce 100
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>         - **Damage** damage 30
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>         - **Lifetime** lasts 0.05s
>         - **PierceUpTowers** increase 1 · lasts 8s · use Tower Position yes
>         - **DamageUpTowers** increase 1 · lasts 8s · use Tower Position yes
>         - **HeatItUpDamageBuff** lasts 8s · use Tower Position yes
>         - **DamageUpTagTowers** increase 2 · bloon Tag Lead, Ddt · bloon Tags Lead, Ddt · lasts 8s · use Tower Position yes
>           - **Bonus damage** +2 damage vs Lead, Ddt
> - **Ability (Cocktail of Fire)** cooldown 30s
>   - **Activates attack** lasts 1s
>     - **Attack (Wall)** camo ✓ · range 41 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Splits into** fraction 1
>             - **Projectile (FireSplash)** pierce 60
>               - **Lifetime** rounds ∞ · use Round Time yes · lasts 12s
>               - **RefreshPierce** every 0.1
>               - **ClearHitBloons** every 0.1
>               - **Damage** damage 5
>               - **Applies to bloon** layers 1 · lasts 10.05s
>                 - **DamageOverTimeForTag** damage 8 · every 1 · tag Moabs
>       - **TargetTrackOrDefault** use Tower Range yes
> - **Ability (Firestorm)** cooldown 60s
>     - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce ∞
>           - **FilterOutTag** tag Moabs
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>           - **Damage** damage 10
>             - **FilterOutTag** tag Moabs
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>           - **Lifetime** lasts 0.05s
>           - **Applies to bloon** layers ∞ · lasts 10.05s
>             - **Damage over time** damage 15 · can't damage Purple · every 0.5 · is Fire Based yes
>           - **PierceUpTowers** increase 1 · lasts 8s · use Tower Position yes
>           - **HeatItUpDamageBuff** lasts 8s · use Tower Position yes
>           - **DamageUpTowers** increase 1 · lasts 8s · use Tower Position yes
>           - **DamageUpTagTowers** increase 2 · bloon Tag Lead, Ddt · bloon Tags Lead, Ddt · lasts 8s · use Tower Position yes
>             - **Bonus damage** +2 damage vs Lead, Ddt
>     - **Attack (MOABAttack)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce ∞
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>           - **Damage** damage 50
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>           - **Lifetime** lasts 0.05s
>           - **Applies to bloon** layers 1 · lasts 10.05s
>             - **Damage over time** damage 30 · can't damage Purple · every 1 · is Fire Based yes
> - **PyrotechnicsSupport** is Global yes · percent Increase 0.2
