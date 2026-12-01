---
tags:
  - btd6/hero
cost: 800
cost_hard: 865
xp_scale: 1.425
range: 27
damage: 3
pierce: 1
cooldown: 1.1
camo: false
role: "Giant Monkey"
---

# Pat Fusty

[[Bloons TD 6]] › [[Heroes]] · **Giant Monkey** · game data v57.4

> [!summary] At a glance
> *Pat is a huge Monkey of enormous strength. His unique size and power is a great asset in the war on Bloons.*
> **Cost** **$800** · E $680 · H $865 · I $960 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land, water · **Range** 27 · **Damage** 3 · **Pierce** 1 · **Cooldown** 1.1s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 27
- **PlacementAreaTypeHeightSetting** water Height -5
- **Attack** camo ✗ · attack Through Walls yes · fixed Range yes
  - **Weapon** cooldown 1.1s
    - **Projectile** max pierce 1 · pierce 1
      - **Damage** damage 3
      - **Lifetime** lasts 0.05s
        - **Projectile (AOE)** pierce 10
          - **Damage** damage 2
          - **Lifetime** lasts 0.05s
          - **Bonus damage (Ceramic)** +2 damage vs Ceramic
      - **Bonus damage (Ceramic)** +2 damage vs Ceramic
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Pat slams Bloons into the ground. |
| 2 | 257 | Increase radius of slam attack. |
| 3 | 913 | Rallying Roar: All nearby Monkeys can pop +1 layer for a short time. |
| 4 | 2,338 | Increased attack speed. |
| 5 | 4,989 | Sometimes does a powerful slap that pushes Bloons away from the exit. |
| 6 | 9,663 | Bloons struck by Pat are stunned for a short time. |
| 7 | 17,045 | Pat has increased pierce and deals more damage. |
| 8 | 28,901 | Increased attack speed. |
| 9 | 42,268 | Increased attack range, and Rallying Roar further increases damage of rallied Monkeys. |
| 10 | 61,677 | Big Squeeze: Grabs a MOAB, BFB, DDT (if visible), or ZOMG and crushes it to bits over 5 seconds. |
| 11 | 85,019 | Attack pops more layers. |
| 12 | 105,539 | Increased attack speed. |
| 13 | 129,265 | Attack stuns Bloons for longer and can stun MOAB-Class Bloons very briefly. |
| 14 | 150,555 | Rallying Roar increased duration and increased damage of rallied monkeys. |
| 15 | 173,897 | Slam and Slap attacks can hit more Bloons. |
| 16 | 199,291 | Pat deals much more damage to Ceramic Bloons. |
| 17 | 226,737 | Increased attack speed. |
| 18 | 256,235 | Increased pierce. |
| 19 | 279,705 | Attack pops more layers. |
| 20 | 304,329 | Big Squeeze can hug several big Bloons at once, with such intensity nearby Bloons are left stunned! |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increase radius of slam attack.*

- removed **PlacementAreaTypeHeightSetting**

### Level 3
*Rallying Roar: All nearby Monkeys can pop +1 layer for a short time.*

- new **PlacementAreaTypeHeightSetting**: water Height -5
- new **Ability (Rallying Roar)**: cooldown 45s
- new **Ability (Rallying Roar) › ActivateTowerDamageSupportZone**: damage Increase 1 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 8s · use Tower Range yes

### Level 4
*Increased attack speed.*

- **Attack › Weapon**: cooldown 1.1s → cooldown 0.9s
- removed **PlacementAreaTypeHeightSetting**

### Level 5
*Sometimes does a powerful slap that pushes Bloons away from the exit.*

- new **Attack › Weapon › AlternateProjectile**: every 5
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap)**: pierce 8
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › FilterOutTag (ProjectileSlap)**: tag Bfb · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › FilterOutTag (ProjectileSlap) #2**: tag Zomg · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › FilterOutTag (ProjectileSlap) #3**: tag Ddt · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › FilterOutTag (ProjectileSlap) #4**: tag Bad · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Filter › FilterOutTag (ProjectileSlap)**: tag Bfb · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Filter › FilterOutTag (ProjectileSlap) #2**: tag Zomg · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Filter › FilterOutTag (ProjectileSlap) #3**: tag Ddt · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Filter › FilterOutTag (ProjectileSlap) #4**: tag Bad · disable When Support Mutator IDs false
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › BloonSlap**: value For Normal Bloons 1 · value For Ceramic Bloons 4 · lasts 1s
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE)**: pierce 10
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Damage**: damage 2
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Bonus damage (Ceramic)**: +2 damage vs Ceramic

### Level 6
*Bloons struck by Pat are stunned for a short time.*

- new **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Slow**: layers ∞ · lasts 0.3s
- new **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › SlowModifierForTag**: tag Moabs · slow Id Stun:Normal · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes · lifespan Override -1
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Slow**: layers ∞ · lasts 0.3s
- new **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › SlowModifierForTag**: tag Moabs · slow Id Stun:Normal · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes · lifespan Override -1

### Level 7
*Pat has increased pierce and deals more damage.*

- **Attack › Weapon › Projectile › Damage**: damage 3 → damage 4
- **Attack › Weapon › Projectile › Splits into › Projectile (AOE)**: pierce 10 → pierce 20
- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Damage**: damage 2 → damage 3
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE)**: pierce 10 → pierce 20
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Damage**: damage 2 → damage 3

### Level 8
*Increased attack speed.*

- **Attack › Weapon**: cooldown 0.9s → cooldown 0.75s

### Level 9
*Increased attack range, and Rallying Roar further increases damage of rallied Monkeys.*

- **Tower**: range 27 → range 30
- **Ability (Rallying Roar) › ActivateTowerDamageSupportZone**: damage Increase 1 → damage Increase 2

### Level 10
*Big Squeeze: Grabs a MOAB, BFB, DDT (if visible), or ZOMG and crushes it to bits over 5 seconds.*

- new **Ability (Big Squeeze)**: cooldown 20s
- new **Ability (Big Squeeze) › Activates attack**: lasts 0.05s
- new **Ability (Big Squeeze) › Activates attack › Attack**: camo ✗ · range 35
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze)**: max pierce 1 · pierce 1
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Damage**: damage ∞
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Slow**: layers ∞ · cascade Mutators yes · lasts 6s
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Lifetime**: lasts 0.05s
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › SwitchAnimStateForBloonType**: non Moabs Anim Id -1 · moab Anim Id 5 · bfb Anim Id 7 · zomg Anim Id 9 · ddt Anim Id 8 · bad Anim Id -1
- new **Ability (Big Squeeze) › Activates attack › Attack › Filter › FilterOutTag (Attack)**: tag Bad
- new **Ability (Big Squeeze) › Activates attack › Attack › Filter › FilterOutTag (Attack) #2**: tag Miniboss
- new **Ability (Big Squeeze) › Activates attack › Attack › Filter › FilterOutTag (Attack) #3**: tag Rock
- new **Ability (Big Squeeze) › Activates attack › Attack › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Big Squeeze) › PauseAllOtherAttacks**: lasts 5.05s

### Level 11
*Attack pops more layers.*

- **Attack › Weapon › Projectile › Damage**: damage 4 → damage 5
- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Damage**: damage 3 → damage 4
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Damage**: damage 3 → damage 4

### Level 12
*Increased attack speed.*

- **Attack › Weapon**: cooldown 0.75s → cooldown 0.65s

### Level 13
*Attack stuns Bloons for longer and can stun MOAB-Class Bloons very briefly.*

- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Slow**: lasts 0.3s → lasts 0.5s
- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › SlowModifierForTag**: lifespan Override -1 → lifespan Override 0.2 · ~~slow Multiplier 1~~ · ~~reset To Unmodified yes~~ · ~~prevent Mutation yes~~
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Slow**: lasts 0.3s → lasts 0.5s
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › SlowModifierForTag**: lifespan Override -1 → lifespan Override 0.2 · ~~slow Multiplier 1~~ · ~~reset To Unmodified yes~~ · ~~prevent Mutation yes~~

### Level 14
*Rallying Roar increased duration and increased damage of rallied monkeys.*

- **Ability (Rallying Roar) › ActivateTowerDamageSupportZone**: range 40 · damage Increase 2 → damage Increase 3 · lasts 8s → lasts 10s

### Level 15
*Slam and Slap attacks can hit more Bloons.*

- **Attack › Weapon › Projectile › Splits into › Projectile (AOE)**: pierce 20 → pierce 30
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap)**: pierce 8 → pierce 16
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE)**: pierce 20 → pierce 30

### Level 16
*Pat deals much more damage to Ceramic Bloons.*

- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +8 damage vs Ceramic
- **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +7 damage vs Ceramic
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +8 damage vs Ceramic

### Level 17
*Increased attack speed.*

- **Attack › Weapon**: cooldown 0.65s → cooldown 0.55s

### Level 18
*Increased pierce.*

- **Attack › Weapon › Projectile › Splits into › Projectile (AOE)**: pierce 30 → pierce 40
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE)**: pierce 30 → pierce 40

### Level 19
*Attack pops more layers.*

- **Attack › Weapon › Projectile › Damage**: damage 5 → damage 10
- **Attack › Weapon › Projectile › Splits into › Projectile (AOE) › Damage**: damage 4 → damage 9
- **Attack › Weapon › AlternateProjectile › Projectile (ProjectileSlap) › Splits into › Projectile (AOE) › Damage**: damage 4 → damage 9

### Level 20
*Big Squeeze can hug several big Bloons at once, with such intensity nearby Bloons are left stunned!*

- **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze)**: max pierce 1 → max pierce 4 · pierce 1 → pierce 4
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › FilterOutTag**: tag Bad
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Filter › FilterOutTag**: tag Bad
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Splits into › Projectile (SqueezeStun)**: pierce 40 · cant Create Sub Projectiles yes
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Splits into › Projectile (SqueezeStun) › Damage**: damage 1
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Splits into › Projectile (SqueezeStun) › Lifetime**: lasts 0.05s
- new **Ability (Big Squeeze) › Activates attack › Attack › Weapon › Projectile (ProjectileSqueeze) › Splits into › Projectile (SqueezeStun) › Slow**: layers ∞ · lasts 6s · dont Remove On Bloon Degrade yes

> [!abstract]- Full stats at level 20
> - **Tower** range 30
> - **Attack** camo ✗ · attack Through Walls yes · fixed Range yes
>   - **Weapon** cooldown 0.55s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 10
>       - **Lifetime** lasts 0.05s
>         - **Projectile (AOE)** pierce 40
>           - **Damage** damage 9
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Ceramic)** +8 damage vs Ceramic
>           - **Slow** layers ∞ · lasts 0.5s
>           - **SlowModifierForTag** tag Moabs · slow Id Stun:Normal · lifespan Override 0.2
>       - **Bonus damage (Ceramic)** +7 damage vs Ceramic
>     - **AlternateProjectile** every 5
>       - **Projectile (ProjectileSlap)** pierce 16
>         - **FilterOutTag (ProjectileSlap)** tag Bfb · disable When Support Mutator IDs false
>         - **FilterOutTag (ProjectileSlap) #2** tag Zomg · disable When Support Mutator IDs false
>         - **FilterOutTag (ProjectileSlap) #3** tag Ddt · disable When Support Mutator IDs false
>         - **FilterOutTag (ProjectileSlap) #4** tag Bad · disable When Support Mutator IDs false
>           - **FilterOutTag (ProjectileSlap)** tag Bfb · disable When Support Mutator IDs false
>           - **FilterOutTag (ProjectileSlap) #2** tag Zomg · disable When Support Mutator IDs false
>           - **FilterOutTag (ProjectileSlap) #3** tag Ddt · disable When Support Mutator IDs false
>           - **FilterOutTag (ProjectileSlap) #4** tag Bad · disable When Support Mutator IDs false
>         - **BloonSlap** value For Normal Bloons 1 · value For Ceramic Bloons 4 · lasts 1s
>         - **Lifetime** lasts 0.05s
>           - **Projectile (AOE)** pierce 40
>             - **Damage** damage 9
>             - **Lifetime** lasts 0.05s
>             - **Bonus damage (Ceramic)** +8 damage vs Ceramic
>             - **Slow** layers ∞ · lasts 0.5s
>             - **SlowModifierForTag** tag Moabs · slow Id Stun:Normal · lifespan Override 0.2
> - **Ability (Rallying Roar)** cooldown 45s
>   - **ActivateTowerDamageSupportZone** range 40 · damage Increase 3 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · use Tower Range yes
> - **Ability (Big Squeeze)** cooldown 20s
>   - **Activates attack** lasts 0.05s
>     - **Attack** camo ✗ · range 35
>       - **Weapon** cooldown 99999s
>         - **Projectile (ProjectileSqueeze)** max pierce 4 · pierce 4
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **FilterOutTag** tag Bad
>           - **Slow** layers ∞ · cascade Mutators yes · lasts 6s
>           - **Damage** damage ∞
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>             - **FilterOutTag** tag Bad
>           - **Lifetime** lasts 0.05s
>             - **Projectile (SqueezeStun)** pierce 40 · cant Create Sub Projectiles yes
>               - **Damage** damage 1
>               - **Lifetime** lasts 0.05s
>               - **Slow** layers ∞ · lasts 6s · dont Remove On Bloon Degrade yes
>         - **SwitchAnimStateForBloonType** non Moabs Anim Id -1 · moab Anim Id 5 · bfb Anim Id 7 · zomg Anim Id 9 · ddt Anim Id 8 · bad Anim Id -1
>         - **FilterOutTag (Attack)** tag Bad
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>         - **FilterOutTag (Attack) #2** tag Miniboss
>         - **FilterOutTag (Attack) #3** tag Rock
>   - **PauseAllOtherAttacks** lasts 5.05s
