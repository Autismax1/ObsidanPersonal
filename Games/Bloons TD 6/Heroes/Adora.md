---
tags:
  - btd6/hero
cost: 1000
cost_hard: 1080
xp_scale: 1.71
range: 45
damage: 1
pierce: 5
cooldown: 1
camo: false
role: "High Priestess"
---

# Adora

[[Bloons TD 6]] › [[Heroes]] · **High Priestess** · game data v57.4

> [!summary] At a glance
> *Adora's devotion compels her to strike Bloons down with furious vengeance.*
> **Cost** **$1,000** · E $850 · H $1,080 · I $1,200 · **XP to level 20** 365,190 (×1.71 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 45 · **Damage** 1 · **Pierce** 5 · **Cooldown** 1s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 45
- **Attack** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 1s
    - **AdoraEmission** count 1 · angle Between 30
    - **Projectile (BaseProjectile)** pierce 5
      - **Damage** damage 1 · can't damage Purple
      - **AdoraTrackTarget** rotation 9 · minimum Speed 70 · maximum Speed 360 · acceleration 20 · accelerate In Angle 5 · start Decelerating If Angle Greater Than 30 · lasts 1.5s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Divine Bolt seeks out and destroys. |
| 2 | 308 | Increased attack range. |
| 3 | 1,095 | The Long Arm of Light: Greatly increases attack range and power for a short time & damages all Bloon Types. |
| 4 | 2,805 | Shoots double Divine Bolts. |
| 5 | 5,986 | Divine bolts pierce through more Bloons. |
| 6 | 11,595 | Shoots 3 Divine Bolts at a time. |
| 7 | 20,453 | Blood Sacrifice: Sacrifice a targeted Tower to grant Adora large amounts of XP and boost her attack range and rate of fire for a short time. |
| 8 | 34,680 | Shoots 4 Divine Bolts at a time. |
| 9 | 50,720 | Increased attack range and increased damage to Fortified Bloons. |
| 10 | 74,010 | Ball of Light: Brings forth a powerful ball of energy to strike down the Bloons. |
| 11 | 102,020 | Adora increases attack speed. |
| 12 | 126,644 | Shoots 5 Divine Bolts at a time. |
| 13 | 155,116 | Divine Bolts pierce through even more Bloons. Increased damage to Fortified Bloons. |
| 14 | 180,663 | Shoots 6 Divine Bolts at a time. |
| 15 | 208,673 | Divine Bolts burn through an extra Bloon layer, plus Ball of Light deals more damage. |
| 16 | 239,145 | Long Arm of Light becomes even more deadly. |
| 17 | 272,080 | Adora increases attack speed even more. |
| 18 | 307,477 | Shoots 8 Divine Bolts at a time. |
| 19 | 335,641 | Increased attack range. Increased damage to Fortified Bloons. |
| 20 | 365,190 | Ball of Light is greatly improved, plus increased rate of fire, range, and duration buffs from Sacrifices. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increased attack range.*

- **Tower**: range 45 → range 49

### Level 3
*The Long Arm of Light: Greatly increases attack range and power for a short time & damages all Bloon Types.*

- new **Ability (The Long Arm of Light)**: cooldown 45s
- new **Ability (The Long Arm of Light) › LongArmOfLight**: multiplier 2 · projectile Radius Multiplier 1.5 · lasts 10s

### Level 4
*Shoots double Divine Bolts.*

- **Attack › Weapon › AdoraEmission**: count 1 → count 2

### Level 5
*Divine bolts pierce through more Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 5 → pierce 8

### Level 6
*Shoots 3 Divine Bolts at a time.*

- **Attack › Weapon › AdoraEmission**: count 2 → count 3

### Level 7
*Blood Sacrifice: Sacrifice a targeted Tower to grant Adora large amounts of XP and boost her attack range and rate of fire for a short time.*

- new **Ability (Blood Sacrifice)**: cooldown 30s
- new **Ability (Blood Sacrifice) › BloodSacrifice**: xp Multiplier 4 · rate Bonus Multiplier 0.1 · range Bonus Multiplier 0.1 · buff Duration 10 · buff Duration Frames 600 · bonus Multiplier Per Sacrifice 0.01 · bonus Sacrifice Amount 100 · max Bonus Count 15

### Level 8
*Shoots 4 Divine Bolts at a time.*

- **Attack › Weapon › AdoraEmission**: count 3 → count 4

### Level 9
*Increased attack range and increased damage to Fortified Bloons.*

- **Tower**: range 49 → range 54
- new **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Fortified)**: +1 damage vs Fortified · must Include All Tags yes

### Level 10
*Ball of Light: Brings forth a powerful ball of energy to strike down the Bloons.*

- new **Ability (Ball of Light)**: cooldown 60s
- new **Ability (Ball of Light) › AbilityCreateTower**: is Air Based Tower yes
- new **Ability (Ball of Light) › AbilityCreateTower › Tower (BallOfLightTower)**: tower BallOfLightTower

### Level 11
*Adora increases attack speed.*

- **Attack › Weapon**: cooldown 1s → cooldown 0.85s

### Level 12
*Shoots 5 Divine Bolts at a time.*

- **Attack › Weapon › AdoraEmission**: count 4 → count 5

### Level 13
*Divine Bolts pierce through even more Bloons. Increased damage to Fortified Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 8 → pierce 11
- **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Fortified)**: +1 damage vs Fortified → +2 damage vs Fortified

### Level 14
*Shoots 6 Divine Bolts at a time.*

- **Attack › Weapon › AdoraEmission**: count 5 → count 6

### Level 15
*Divine Bolts burn through an extra Bloon layer, plus Ball of Light deals more damage.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 2

### Level 16
*Long Arm of Light becomes even more deadly.*

- **Ability (The Long Arm of Light) › LongArmOfLight**: damage Increase 2 · lasts 10s → lasts 15s

### Level 17
*Adora increases attack speed even more.*

- **Attack › Weapon**: cooldown 0.85s → cooldown 0.7s

### Level 18
*Shoots 8 Divine Bolts at a time.*

- **Attack › Weapon › AdoraEmission**: count 6 → count 8

### Level 19
*Increased attack range. Increased damage to Fortified Bloons.*

- **Tower**: range 54 → range 59
- **Attack › Weapon › Projectile (BaseProjectile) › Bonus damage (Fortified)**: +2 damage vs Fortified → +3 damage vs Fortified

### Level 20
*Ball of Light is greatly improved, plus increased rate of fire, range, and duration buffs from Sacrifices.*

- new **AdoraSunGodTransformation**: damage Bonus 24 · pierce Bonus 30 · ball Of Light Damage Bonus 180 · ball Of Light Pierce Bonus 5 · upgrade Animation 4 · weapon Delay 5 · upgrade Animation Dark Path 4
- new **AdoraSunGodTransformation › LongArmOfLight**: multiplier 2 · projectile Radius Multiplier 1.5 · damage Increase 2 · lasts 15s
- new **AdoraSunGodTransformation › Tower (BallOfLightTower)**: tower BallOfLightTower
- **Ability (Blood Sacrifice) › BloodSacrifice**: buff Duration 10 → buff Duration 60 · buff Duration Frames 600 → buff Duration Frames 3600 · max Bonus Count 15 → max Bonus Count 40

> [!abstract]- Full stats at level 20
> - **Tower** range 59
> - **AdoraSunGodTransformation** damage Bonus 24 · pierce Bonus 30 · ball Of Light Damage Bonus 180 · ball Of Light Pierce Bonus 5 · upgrade Animation 4 · weapon Delay 5 · upgrade Animation Dark Path 4
>   - **LongArmOfLight** multiplier 2 · projectile Radius Multiplier 1.5 · damage Increase 2 · lasts 15s
>   - **Tower (BallOfLightTower)** tower BallOfLightTower
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.7s
>     - **AdoraEmission** count 8 · angle Between 30
>     - **Projectile (BaseProjectile)** pierce 11
>       - **Damage** damage 2 · can't damage Purple
>       - **AdoraTrackTarget** rotation 9 · minimum Speed 70 · maximum Speed 360 · acceleration 20 · accelerate In Angle 5 · start Decelerating If Angle Greater Than 30 · lasts 1.5s
>       - **Bonus damage (Fortified)** +3 damage vs Fortified · must Include All Tags yes
> - **Ability (The Long Arm of Light)** cooldown 45s
>   - **LongArmOfLight** multiplier 2 · projectile Radius Multiplier 1.5 · damage Increase 2 · lasts 15s
> - **Ability (Blood Sacrifice)** cooldown 30s
>   - **BloodSacrifice** xp Multiplier 4 · rate Bonus Multiplier 0.1 · range Bonus Multiplier 0.1 · buff Duration 60 · buff Duration Frames 3600 · bonus Multiplier Per Sacrifice 0.01 · bonus Sacrifice Amount 100 · max Bonus Count 40
> - **Ability (Ball of Light)** cooldown 60s
>   - **AbilityCreateTower** is Air Based Tower yes
>     - **Tower (BallOfLightTower)** tower BallOfLightTower
