---
tags:
  - btd6/hero
cost: 700
cost_hard: 755
xp_scale: 1
range: 55
damage: 2
pierce: 10
cooldown: 1.2
camo: false
role: "Artillery Commander"
---

# Striker Jones

[[Bloons TD 6]] › [[Heroes]] · **Artillery Commander** · game data v57.4

> [!summary] At a glance
> *Striker Jones is a strong Commander who uses his knowledge of long range combat to greatly boost the power of explosives.*
> **Cost** **$700** · E $595 · H $755 · I $840 · **XP to level 20** 213,560 (×1 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 55 · **Damage** 2 · **Pierce** 10 · **Cooldown** 1.2s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 55
- **Attack (BaseAttack)** camo ✗
  - **Weapon** cooldown 1.2s
    - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
      - **Travel** speed 225 · lasts 1.2s
        - **Projectile (BaseExplosion)** pierce 10
          - **Damage** damage 2 · can't damage Black
          - **Lifetime** lasts 0.1s
          - **PushBack** push Amount 5 · only If Damaged yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Striker Jones shoots a powerful bazooka to explode the Bloons and push them back on hit. |
| 2 | 180 | Increased blast radius. |
| 3 | 640 | Concussive Shell: Shoots a guided shell following target priority, stunning whatever Bloon it hits. |
| 4 | 1,640 | All Bomb Shooters and Mortar Monkeys on screen shoot 10% faster. |
| 5 | 3,500 | Makes all Black Bloons less resistant to explosive damage from all Monkeys. |
| 6 | 6,780 | Blast radius and pops for Jones' normal attacks increases greatly. |
| 7 | 11,960 | Pops 4 layers per shot and Mortar Monkeys blast radius increased by 10%. Target Focus: For 15 seconds Mortar Monkeys target touch/cursor with increased accuracy. |
| 8 | 20,280 | Towers near the hero get +5% range and +25% pierce. |
| 9 | 29,660 | Increased attack speed and increased Concussive Shell pierce, damage, and stun. |
| 10 | 43,280 | Artillery Command: Resets cooldown on all Bomb Shooters and Mortar Monkeys. |
| 11 | 59,660 | Increased attack speed. |
| 12 | 74,060 | Slightly increased attack range and pops 2 extra layers per shot. |
| 13 | 90,710 | Increased attack speed. |
| 14 | 105,650 | Concussive Shell affects a larger area and for a longer duration. |
| 15 | 122,030 | Concussive Shell cooldown reduced to 11 seconds. |
| 16 | 139,850 | Increased attack speed. |
| 17 | 159,110 | Increased range and pops 8 layers per shot. |
| 18 | 179,810 | All Bomb Shooters and Mortar Monkeys attack an additional 10% faster. |
| 19 | 196,280 | Increased attack speed and makes all Black Bloons vulnerable to explosive damage. |
| 20 | 213,560 | Artillery Command also gives double damage and pops per shot to all Bomb Shooters and Mortar Monkeys for 10 seconds. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increased blast radius.*

- no stat change in the model

### Level 3
*Concussive Shell: Shoots a guided shell following target priority, stunning whatever Bloon it hits.*

- new **Ability (Concussive Shell)**: cooldown 16s
- new **Ability (Concussive Shell) › Activates attack › Attack**: camo ✗ · range 2000 · attack Through Walls yes
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › Travel**: speed 180 · lasts 11.11s
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 36
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Slow**: layers ∞ · lasts 1s
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierMoab)**: tag Moab · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 0.6
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierDdt)**: tag Ddt · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 0.6
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierBfb)**: tag Bfb · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 0.45
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierZomg)**: tag Zomg · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 0.3
- new **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › Seeking**: distance 2000 · track New Targets yes · max Seek Angle 180 · ignore Seek Angle yes · turn Rate 360
- new **Ability (Concussive Shell) › Activates attack › Attack › Filter › FilterOutTag**: tag Bad

### Level 4
*All Bomb Shooters and Mortar Monkeys on screen shoot 10% faster.*

- new **RateSupportExplosive**: is Global yes · multiplier 0.9
- new **RateSupportExplosive › FilterInBaseTowerId**: base Ids BombShooter, MortarMonkey

### Level 5
*Makes all Black Bloons less resistant to explosive damage from all Monkeys.*

- new **AddBehaviorToBloonInZone**: zone Radius ∞
- new **AddBehaviorToBloonInZone › IgnoreDmgImmunity**: remove Bloon Properties 2 · chance 0.5
- new **SupportRemoveFilterOutTag**: is Custom Radius yes · custom Radius ∞ · remove Script With Support Mutator Id HitBlack
- new **AddBehaviorToTowerSupport › SupportRemoveFilterOutTag**: is Custom Radius yes · custom Radius ∞ · remove Script With Support Mutator Id HitBlack

### Level 6
*Blast radius and pops for Jones' normal attacks increases greatly.*

- **Attack (BaseAttack) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseExplosion)**: pierce 10 → pierce 20
- **SupportRemoveFilterOutTag**: is Global yes
- **AddBehaviorToTowerSupport › SupportRemoveFilterOutTag**: is Global yes

### Level 7
*Pops 4 layers per shot and Mortar Monkeys blast radius increased by 10%. Target Focus: For 15 seconds Mortar Monkeys target touch/cursor with increased accuracy.*

- **Attack (BaseAttack) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseExplosion) › Damage**: damage 2 → damage 4
- new **ProjectileRadiusSupport**: is Global yes · multiplier 1.1 · filter Towers MortarMonkey
- new **Ability (Target Focus)**: cooldown 45s
- new **Ability (Target Focus) › ActivateTempTargetPrioSupportZone**: range ∞ · max Num Towers Modified ∞ · lasts 15s · accuracy Improvement Percent 0.3
- new **Ability (Target Focus) › ActivateTempTargetPrioSupportZone › FilterInBaseTowerId**: base Ids MortarMonkey
- new **Ability (Target Focus) › ActivateTempTargetPrioSupportZone › TargetPointer**: custom Name FollowTouch

### Level 8
*Towers near the hero get +5% range and +25% pierce.*

- new **RateSupportBombExpert**: range Multiplier 0.05 · pierce Multiplier 0.25

### Level 9
*Increased attack speed and increased Concussive Shell pierce, damage, and stun.*

- **Attack (BaseAttack) › Weapon**: cooldown 1.2s → cooldown 1s
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 36 → pierce 48
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Slow**: lasts 1s → lasts 4s
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 → damage 12
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierMoab)**: lifespan Override 0.6 → lifespan Override 2.4
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierDdt)**: lifespan Override 0.6 → lifespan Override 2.4
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierBfb)**: lifespan Override 0.45 → lifespan Override 1.8
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierZomg)**: lifespan Override 0.3 → lifespan Override 1.2

### Level 10
*Artillery Command: Resets cooldown on all Bomb Shooters and Mortar Monkeys.*

- new **Ability (Artillery Command)**: cooldown 80s

### Level 11
*Increased attack speed.*

- **Attack (BaseAttack) › Weapon**: cooldown 1s → cooldown 0.8s

### Level 12
*Slightly increased attack range and pops 2 extra layers per shot.*

- **Tower**: range 55 → range 58
- **Attack (BaseAttack) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseExplosion) › Damage**: damage 4 → damage 6

### Level 13
*Increased attack speed.*

- **Attack (BaseAttack) › Weapon**: cooldown 0.8s → cooldown 0.6s

### Level 14
*Concussive Shell affects a larger area and for a longer duration.*

- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Slow**: lasts 4s → lasts 6s
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierMoab)**: lifespan Override 2.4 → lifespan Override 3.6
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierDdt)**: lifespan Override 2.4 → lifespan Override 3.6
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierBfb)**: lifespan Override 1.8 → lifespan Override 2.7
- **Ability (Concussive Shell) › Activates attack › Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag (SlowModifierZomg)**: lifespan Override 1.2 → lifespan Override 1.8

### Level 15
*Concussive Shell cooldown reduced to 11 seconds.*

- **Ability (Concussive Shell)**: cooldown 16s → cooldown 11s

### Level 16
*Increased attack speed.*

- **Attack (BaseAttack) › Weapon**: cooldown 0.6s → cooldown 0.45s

### Level 17
*Increased range and pops 8 layers per shot.*

- **Tower**: range 58 → range 60
- **Attack (BaseAttack) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseExplosion) › Damage**: damage 6 → damage 8

### Level 18
*All Bomb Shooters and Mortar Monkeys attack an additional 10% faster.*

- **RateSupportExplosive**: multiplier 0.9 → multiplier 0.81

### Level 19
*Increased attack speed and makes all Black Bloons vulnerable to explosive damage.*

- **Attack (BaseAttack) › Weapon**: cooldown 0.45s → cooldown 0.3s
- **AddBehaviorToBloonInZone › IgnoreDmgImmunity**: chance 0.5 → chance 1

### Level 20
*Artillery Command also gives double damage and pops per shot to all Bomb Shooters and Mortar Monkeys for 10 seconds.*

- new **Ability (Artillery Command) › ArtilleryCommand**: gives Buff yes · buff Frames 600

> [!abstract]- Full stats at level 20
> - **Tower** range 60
> - **Attack (BaseAttack)** camo ✗
>   - **Weapon** cooldown 0.3s
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
>       - **Travel** speed 225 · lasts 1.2s
>         - **Projectile (BaseExplosion)** pierce 20
>           - **Damage** damage 8 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **PushBack** push Amount 5 · only If Damaged yes
> - **Ability (Concussive Shell)** cooldown 11s
>     - **Attack** camo ✗ · range 2000 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 180 · lasts 11.11s
>             - **Projectile (Explosion)** pierce 48
>               - **Slow** layers ∞ · lasts 6s
>               - **Damage** damage 12
>               - **Lifetime** lasts 0.1s
>               - **SlowModifierForTag (SlowModifierMoab)** tag Moab · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 3.6
>               - **SlowModifierForTag (SlowModifierDdt)** tag Ddt · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 3.6
>               - **SlowModifierForTag (SlowModifierBfb)** tag Bfb · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 2.7
>               - **SlowModifierForTag (SlowModifierZomg)** tag Zomg · slow Id Stun:Strong · slow Multiplier 1 · lifespan Override 1.8
>           - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 180 · ignore Seek Angle yes · turn Rate 360
>         - **FilterOutTag** tag Bad
> - **Ability (Target Focus)** cooldown 45s
>   - **ActivateTempTargetPrioSupportZone** range ∞ · max Num Towers Modified ∞ · lasts 15s · accuracy Improvement Percent 0.3
>     - **FilterInBaseTowerId** base Ids MortarMonkey
>     - **TargetPointer** custom Name FollowTouch
> - **RateSupportExplosive** is Global yes · multiplier 0.81
>   - **FilterInBaseTowerId** base Ids BombShooter, MortarMonkey
> - **ProjectileRadiusSupport** is Global yes · multiplier 1.1 · filter Towers MortarMonkey
> - **AddBehaviorToBloonInZone** zone Radius ∞
>   - **IgnoreDmgImmunity** remove Bloon Properties 2 · chance 1
> - **SupportRemoveFilterOutTag** is Global yes · is Custom Radius yes · custom Radius ∞ · remove Script With Support Mutator Id HitBlack
>   - **SupportRemoveFilterOutTag** is Global yes · is Custom Radius yes · custom Radius ∞ · remove Script With Support Mutator Id HitBlack
> - **RateSupportBombExpert** range Multiplier 0.05 · pierce Multiplier 0.25
> - **Ability (Artillery Command)** cooldown 80s
>   - **ArtilleryCommand** gives Buff yes · buff Frames 600
