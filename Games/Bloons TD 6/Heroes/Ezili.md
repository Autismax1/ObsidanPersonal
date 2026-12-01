---
tags:
  - btd6/hero
cost: 550
cost_hard: 595
xp_scale: 1.425
range: 40
damage: 1
pierce: 1
cooldown: 1.2
camo: true
role: "Voodoo Monkey"
---

# Ezili

[[Bloons TD 6]] › [[Heroes]] · **Voodoo Monkey** · game data v57.4

> [!summary] At a glance
> *Ezili is a wielder of dark arts and manipulator of Bloons. Beware.*
> **Cost** **$550** · E $470 · H $595 · I $660 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 40 · **Damage** 1 · **Pierce** 1 · **Cooldown** 1.2s · **Camo** ✓

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 40
- **Attack** camo ✓ · attack Through Walls yes
  - **Weapon** cooldown 1.2s
    - **Projectile (BaseProjectile)** max pierce 1 · pierce 1 · check Collision Interval -1
      - **Damage** damage 1 · can't damage Purple
      - **Applies to bloon** layers ∞ · lasts 2.6s · apply Only If Damaged yes
        - **Damage over time** damage 2 · can't damage Purple · every 2.5
      - **On hit** pass On Collided With yes
        - **Projectile (Splat)** pierce 5
          - **Lifetime** lasts 0.1s
          - **Damage** damage 1 · can't damage Purple
          - **Bonus damage (Moabs)** must Include All Tags yes
      - **Bonus damage (Moabs)** must Include All Tags yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Ezili curses Bloons with dark voodoo power. |
| 2 | 257 | Increased attack range. |
| 3 | 913 | Heartstopper: allows Purple popping and prevents any regrow from happening for 10 seconds. |
| 4 | 2,338 | Ezili's main attack now curses multiple Bloons. |
| 5 | 4,989 | Increased attack speed. |
| 6 | 9,663 | Ezili's attack does far more damage to MOAB-Class Bloons. |
| 7 | 17,045 | Sacrificial Totem: A totem that gives Camo detection, extra pierce, attack range, attack speed, and projectile speed to nearby Monkeys, especially Wizard Monkeys. Drains 10 lives. |
| 8 | 28,901 | Damage over time lasts longer and damages faster. |
| 9 | 42,268 | Ezili's attack strips off Camo, Regrow and Fortified properties from non-MOAB class Bloons. |
| 10 | 61,677 | MOAB Hex: places a curse on a MOAB-Class Bloon, it takes damage every second until annihilated. |
| 11 | 85,019 | Increased attack range. Sacrificial Totem increases pierce of reanimated Bloons by 50%. |
| 12 | 105,539 | Heartstopper reduced cooldown and increased duration. Deals increased damage to MOABs. |
| 13 | 129,265 | Base attack has larger splash radius and increased pierce. |
| 14 | 150,555 | Heartstopper lasts much longer. |
| 15 | 173,897 | Damage over time lasts longer and damages faster. |
| 16 | 199,291 | Sacrificial Totem lasts longer and costs only 1 life to use. Main attack removes Camo from DDTs. |
| 17 | 226,737 | Base attack has larger splash radius and increased pierce. |
| 18 | 256,235 | Increased attack speed. |
| 19 | 279,705 | Dark voodoo curse pops more layers with each damage tick. |
| 20 | 304,329 | MOAB Hex works faster and can destroy BAD Bloons. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increased attack range.*

- **Tower**: range 40 → range 43

### Level 3
*Heartstopper: allows Purple popping and prevents any regrow from happening for 10 seconds.*

- new **Ability (Heartstopper)**: cooldown 45s
- new **Ability (Heartstopper) › Activates attack**: lasts 10s
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon**: cooldown 0.1s
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile**: pierce ∞
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon**: layers ∞ · lasts 10s
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Lifetime**: lasts 0.1s
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon (HeartstopperBreakPurple)**: layers ∞ · lasts 10s
- new **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon (HeartstopperBreakPurple) › IgnoreDmgImmunity**: remove Bloon Properties 72 · chance 1

### Level 4
*Ezili's main attack now curses multiple Bloons.*

- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon**: layers ∞ · lasts 2.6s · apply Only If Damaged yes
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time**: damage 2 · can't damage Purple · every 2.5

### Level 5
*Increased attack speed.*

- **Attack › Weapon**: cooldown 1.2s → cooldown 1s

### Level 6
*Ezili's attack does far more damage to MOAB-Class Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Moabs)**: +19 damage vs Moabs · ~~must Include All Tags yes~~
- new **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time › Bonus damage (Moabs)**: +28 damage vs Moabs
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Bonus damage (Moabs)**: +19 damage vs Moabs · ~~must Include All Tags yes~~
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time › Bonus damage (Moabs)**: +28 damage vs Moabs
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Bonus damage (Moabs) #2**: must Include All Tags yes
- new **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Moabs) #2**: must Include All Tags yes

### Level 7
*Sacrificial Totem: A totem that gives Camo detection, extra pierce, attack range, attack speed, and projectile speed to nearby Monkeys, especially Wizard Monkeys. Drains 10 lives.*

- new **Ability (Sacrificial Totem)**: cooldown 90s
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner)**: camo ✓ · range 43 · attack Through Walls yes
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner) › Weapon**: cooldown 99999s
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner) › Weapon › Projectile**: pierce 1
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner) › Weapon › Projectile › CreateTower › Tower (SacrificialTotem)**: tower SacrificialTotem
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner) › TargetTrack**: max Offset 5

### Level 8
*Damage over time lasts longer and damages faster.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 2.6s → lasts 5.5s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: every 2.5 → every 1.8
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon**: lasts 2.6s → lasts 5.5s
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time**: every 2.5 → every 1.8
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Bonus damage (Moabs) #2**: ~~must Include All Tags yes~~

### Level 9
*Ezili's attack strips off Camo, Regrow and Fortified properties from non-MOAB class Bloons.*

- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
- new **Attack › Weapon › Projectile (BaseProjectile) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Camo yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Moabs

### Level 10
*MOAB Hex: places a curse on a MOAB-Class Bloon, it takes damage every second until annihilated.*

- new **HexManager › Hex**: damage Percent Of Max 0.04 · every 0.95 · total Duration 25
- new **Ability (MOAB Hex)**: cooldown 60s
- new **Ability (MOAB Hex) › Activates attack › Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile**: pierce 1
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › FilterOutTag**: tag Bad
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Filter › FilterOutTag**: tag Bad
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Lifetime**: lasts 0.1s
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Applies to bloon**: layers 1 · lasts 25s
- new **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Applies to bloon › Hex**: damage Percent Of Max 0.04 · every 0.95 · total Duration 25
- new **Ability (MOAB Hex) › Activates attack › Attack › Filter › FilterMutatedTarget**: mutation Ids EziliHex
- new **Ability (MOAB Hex) › Activates attack › Attack › Filter › FilterWithTags**: inclusive yes
- new **Ability (MOAB Hex) › Activates attack › Attack › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes

### Level 11
*Increased attack range. Sacrificial Totem increases pierce of reanimated Bloons by 50%.*

- **Tower**: range 43 → range 47
- new **EziliSupport**: necro Pierce Multiplier 1.5
- **Ability (Sacrificial Totem) › Activates attack › Attack (TotemSpawner)**: range 43 → range 47

### Level 12
*Heartstopper reduced cooldown and increased duration. Deals increased damage to MOABs.*

- **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Moabs)**: +19 damage vs Moabs → +29 damage vs Moabs
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Bonus damage (Moabs)**: +19 damage vs Moabs → +29 damage vs Moabs
- **Ability (Heartstopper)**: cooldown 45s → cooldown 40s
- **Ability (Heartstopper) › Activates attack**: lasts 10s → lasts 15s
- **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon**: lasts 10s → lasts 15s
- **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon (HeartstopperBreakPurple)**: lasts 10s → lasts 15s

### Level 13
*Base attack has larger splash radius and increased pierce.*

- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat)**: pierce 5 → pierce 15

### Level 14
*Heartstopper lasts much longer.*

- **Ability (Heartstopper) › Activates attack**: lasts 15s → lasts 30s
- **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon**: lasts 15s → lasts 30s
- **Ability (Heartstopper) › Activates attack › Attack (HeartstopperAttack) › Weapon › Projectile › Applies to bloon (HeartstopperBreakPurple)**: lasts 15s → lasts 30s

### Level 15
*Damage over time lasts longer and damages faster.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon**: lasts 5.5s → lasts 6.05s
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: every 1.8 → every 1
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon**: lasts 5.5s → lasts 6.05s
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time**: every 1.8 → every 1

### Level 16
*Sacrificial Totem lasts longer and costs only 1 life to use. Main attack removes Camo from DDTs.*

- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › RemoveBloonModifiers (SplatRemoveDdtCamo)**: cleanse Camo yes · cleanse Only If Damaged yes · bloon Tag Explicit List Ddt
- new **Attack › Weapon › Projectile (BaseProjectile) › RemoveBloonModifiers (RemoveDdtCamo)**: cleanse Camo yes · cleanse Only If Damaged yes · bloon Tag Explicit List Ddt

### Level 17
*Base attack has larger splash radius and increased pierce.*

- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat)**: pierce 15 → pierce 25

### Level 18
*Increased attack speed.*

- **Attack › Weapon**: cooldown 1s → cooldown 0.8s

### Level 19
*Dark voodoo curse pops more layers with each damage tick.*

- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time**: damage 2 → damage 6
- **Attack › Weapon › Projectile (BaseProjectile) › Applies to bloon › Damage over time › Bonus damage (Moabs)**: +28 damage vs Moabs → +25 damage vs Moabs
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time**: damage 2 → damage 6
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Applies to bloon › Damage over time › Bonus damage (Moabs)**: +28 damage vs Moabs → +25 damage vs Moabs

### Level 20
*MOAB Hex works faster and can destroy BAD Bloons.*

- **HexManager › Hex**: damage Percent Of Max 0.04 → damage Percent Of Max 0.05
- **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Moabs)**: +29 damage vs Moabs → +49 damage vs Moabs
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (Splat) › Bonus damage (Moabs)**: +29 damage vs Moabs → +49 damage vs Moabs
- **Ability (MOAB Hex)**: cooldown 60s → cooldown 40s
- **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Applies to bloon › Hex**: damage Percent Of Max 0.04 → damage Percent Of Max 0.05
- removed **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › FilterOutTag**
- removed **Ability (MOAB Hex) › Activates attack › Attack › Weapon › Projectile › Filter › FilterOutTag**

> [!abstract]- Full stats at level 20
> - **Tower** range 47
>   - **Hex** damage Percent Of Max 0.05 · every 0.95 · total Duration 25
> - **EziliSupport** necro Pierce Multiplier 1.5
> - **Attack** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 0.8s
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1 · check Collision Interval -1
>       - **Damage** damage 1 · can't damage Purple
>       - **Bonus damage (Moabs)** +49 damage vs Moabs
>       - **Applies to bloon** layers ∞ · lasts 6.05s · apply Only If Damaged yes
>         - **Damage over time** damage 6 · can't damage Purple · every 1
>           - **Bonus damage (Moabs)** +25 damage vs Moabs
>       - **On hit** pass On Collided With yes
>         - **Projectile (Splat)** pierce 25
>           - **Lifetime** lasts 0.1s
>           - **Damage** damage 1 · can't damage Purple
>           - **Bonus damage (Moabs)** +49 damage vs Moabs
>           - **Applies to bloon** layers ∞ · lasts 6.05s · apply Only If Damaged yes
>             - **Damage over time** damage 6 · can't damage Purple · every 1
>               - **Bonus damage (Moabs)** +25 damage vs Moabs
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
>           - **RemoveBloonModifiers (SplatRemoveDdtCamo)** cleanse Camo yes · cleanse Only If Damaged yes · bloon Tag Explicit List Ddt
>       - **Bonus damage (Moabs) #2** must Include All Tags yes
>       - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Moabs
>       - **RemoveBloonModifiers (RemoveDdtCamo)** cleanse Camo yes · cleanse Only If Damaged yes · bloon Tag Explicit List Ddt
> - **Ability (Heartstopper)** cooldown 40s
>   - **Activates attack** lasts 30s
>     - **Attack (HeartstopperAttack)** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 0.1s
>         - **Projectile** pierce ∞
>           - **Applies to bloon** layers ∞ · lasts 30s
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon (HeartstopperBreakPurple)** layers ∞ · lasts 30s
>             - **IgnoreDmgImmunity** remove Bloon Properties 72 · chance 1
> - **Ability (Sacrificial Totem)** cooldown 90s
>     - **Attack (TotemSpawner)** camo ✓ · range 47 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 1
>             - **Tower (SacrificialTotem)** tower SacrificialTotem
>           - **Lifetime** lasts 0.05s
>       - **TargetTrack** max Offset 5
> - **Ability (MOAB Hex)** cooldown 40s
>     - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 1
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers 1 · lasts 25s
>             - **Hex** damage Percent Of Max 0.05 · every 0.95 · total Duration 25
>         - **FilterMutatedTarget** mutation Ids EziliHex
>         - **FilterWithTags** inclusive yes
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
