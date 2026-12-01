---
tags:
  - btd6/hero
cost: 2000
cost_hard: 2160
xp_scale: 1.71
range: 65
damage: 3
pierce: 12
cooldown: 1.5
camo: false
role: "Tank"
---

# Captain Churchill

[[Bloons TD 6]] › [[Heroes]] · **Tank** · game data v57.4

> [!summary] At a glance
> *In his armored battle tank, the Captain is a no-nonsense powerhouse on the battlefield.*
> **Cost** **$2,000** · E $1,700 · H $2,160 · I $2,400 · **XP to level 20** 365,190 (×1.71 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 65 · **Damage** 3 · **Pierce** 12 · **Cooldown** 1.5s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 65
- **ChurchillBaseRotation** rotation Speed 1
- **Attack** camo ✗
  - **Weapon** cooldown 1.5s
    - **Projectile** pierce ∞
      - **Travel** speed 400 · lasts 0.5s
      - **On pierce used up** pierce Interval 1 · count 3 · minimum Time Difference In Frames 3 · destroy Projectile yes
        - **Projectile (Explosion)** pierce 12
          - **Damage** damage 3 · can't damage Black
          - **Lifetime** lasts 0.1s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Piercing bombs shot from the tank can explode up to 3 times. |
| 2 | 308 | Increased popping power per shot. |
| 3 | 1,095 | Armor Piercing Shells: Shots can pop Black Bloons and do extra damage to Ceramic Bloons. Duration increases as Churchill levels. |
| 4 | 2,805 | Increased attack range. |
| 5 | 5,986 | Adds a fast firing machine gun attack to the tank. |
| 6 | 11,595 | Binoculars allow Churchill to pop Camo Bloons. |
| 7 | 20,453 | Weapons deal more damage and shells can explode more times. |
| 8 | 34,680 | Increased attack speed. |
| 9 | 50,720 | Shells can explode 5 times. |
| 10 | 74,010 | MOAB Barrage: Launches a barrage of shells at up to 10 MOAB-Class Bloons on screen, dealing massive damage each time. |
| 11 | 102,020 | Increased popping power per shell. |
| 12 | 126,644 | Weapons get additional increased damage and shells can explode 6 times. |
| 13 | 155,116 | Armor Piercing Shells pop 3 layers of Bloon and do extra damage to Ceramic and higher. MOAB Barrage damage increased. |
| 14 | 180,663 | Main Gun can pop 3 additional layers and Machine Gun can pop 1 additional layer per shot. |
| 15 | 208,673 | All attacks do extra damage vs Camo, Lead, Fortified, and Stunned Bloons. |
| 16 | 239,145 | Armor Piercing Shells do even more damage. MOAB Barrage damage increased. |
| 17 | 272,080 | Increased attack speed. |
| 18 | 307,477 | All shells pop 3 extra layers of Bloon and Machine Gun can pop 1 additional layer. |
| 19 | 335,641 | Shells can explode 7 times. |
| 20 | 365,190 | MOAB Barrage shells, Main Gun, and Machine Gun do massively increased damage per hit. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increased popping power per shot.*

- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion)**: pierce 12 → pierce 15

### Level 3
*Armor Piercing Shells: Shots can pop Black Bloons and do extra damage to Ceramic Bloons. Duration increases as Churchill levels.*

- new **Ability (Armor Piercing Shells)**: cooldown 30s
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Bonus damage**: +9 damage vs Moabs
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion)**: pierce 15
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Bonus damage**: +9 damage vs Ceramic
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion)**: pierce 15
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Armor Piercing Shells) › MutateCreateProjectileOnExhaustPierceOnAbility**: count Increase 2 · target CPOEPId CreateProjectileOnExhaustPierceModel_MainProjectileCPOEP

### Level 4
*Increased attack range.*

- **Tower**: range 65 → range 75

### Level 5
*Adds a fast firing machine gun attack to the tank.*

- new **Attack (Machine Gun Attack)**: camo ✗
- new **Attack (Machine Gun Attack) › Weapon**: cooldown 0.1s
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile)**: pierce 1
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 2 · can't damage Lead, Frozen
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Lifetime**: lasts 0.1s

### Level 6
*Binoculars allow Churchill to pop Camo Bloons.*

- **Attack**: camo ✗ → camo ✓
- **Attack (Machine Gun Attack)**: camo ✗ → camo ✓

### Level 7
*Weapons deal more damage and shells can explode more times.*

- **Attack › Weapon › Projectile › On pierce used up**: count 3 → count 4
- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Damage**: damage 3 → damage 6
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 2 → damage 4
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 3 → damage 6
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 3 → damage 6

### Level 8
*Increased attack speed.*

- **Attack › Weapon**: cooldown 1.5s → cooldown 1.2s

### Level 9
*Shells can explode 5 times.*

- **Attack › Weapon › Projectile › On pierce used up**: count 4 → count 5

### Level 10
*MOAB Barrage: Launches a barrage of shells at up to 10 MOAB-Class Bloons on screen, dealing massive damage each time.*

- new **Ability (MOAB Barrage)**: cooldown 60s
- new **Ability (MOAB Barrage) › MoabBarrage**: duration Frames 528 · targets 10
- new **Ability (MOAB Barrage) › MoabBarrage › MoabBarrageBloonBehavior**: damage 200 · ignore Immunity For Bloon Types true · initial Delay 0.5 · every 0.5 · missile Display Lifespan 1 · explosion Display Lifespan 2 · random Delay Max 0.3 · num Of Missiles 16

### Level 11
*Increased popping power per shell.*

- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion)**: pierce 15 → pierce 20
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion)**: pierce 15 → pierce 20
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion)**: pierce 15 → pierce 20

### Level 12
*Weapons get additional increased damage and shells can explode 6 times.*

- **Attack › Weapon › Projectile › On pierce used up**: count 5 → count 6
- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Damage**: damage 6 → damage 9
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 4 → damage 6
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 6 → damage 9
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 6 → damage 9

### Level 13
*Armor Piercing Shells pop 3 layers of Bloon and do extra damage to Ceramic and higher. MOAB Barrage damage increased.*

- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab)**: damage Increase 2
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Bonus damage**: +9 damage vs Moabs → +21 damage vs Moabs
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic)**: damage Increase 1
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Bonus damage**: +9 damage vs Ceramic → +21 damage vs Ceramic
- **Ability (MOAB Barrage) › MoabBarrage › MoabBarrageBloonBehavior**: damage 200 → damage 300

### Level 14
*Main Gun can pop 3 additional layers and Machine Gun can pop 1 additional layer per shot.*

- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Damage**: damage 9 → damage 12
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 6 → damage 8
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 9 → damage 12
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 9 → damage 12

### Level 15
*All attacks do extra damage vs Camo, Lead, Fortified, and Stunned Bloons.*

- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Bonus damage (Fortified)**: +4 damage vs Fortified
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Bonus damage (Lead)**: +4 damage vs Lead
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Bonus damage (Camo)**: +4 damage vs Camo
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Fortified)**: +2 damage vs Fortified
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Lead)**: +2 damage vs Lead
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Camo)**: +2 damage vs Camo
- new **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › DamageModifierForBloonState**: bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Bonus damage (Fortified)**: +4 damage vs Fortified
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Bonus damage (Lead)**: +4 damage vs Lead
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Bonus damage (Camo)**: +4 damage vs Camo
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Bonus damage (Fortified)**: +4 damage vs Fortified
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Bonus damage (Lead)**: +4 damage vs Lead
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Bonus damage (Camo)**: +4 damage vs Camo
- new **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes

### Level 16
*Armor Piercing Shells do even more damage. MOAB Barrage damage increased.*

- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab)**: damage Increase 2 → damage Increase 4
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Bonus damage**: +21 damage vs Moabs → +33 damage vs Moabs
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic)**: damage Increase 1 → damage Increase 2
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Bonus damage**: +21 damage vs Ceramic → +33 damage vs Ceramic
- **Ability (MOAB Barrage) › MoabBarrage › MoabBarrageBloonBehavior**: damage 300 → damage 600

### Level 17
*Increased attack speed.*

- **Attack › Weapon**: cooldown 1.2s → cooldown 0.9s

### Level 18
*All shells pop 3 extra layers of Bloon and Machine Gun can pop 1 additional layer.*

- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Damage**: damage 12 → damage 15
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 8 → damage 12
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Fortified)**: +2 damage vs Fortified → +4 damage vs Fortified
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Lead)**: +2 damage vs Lead → +4 damage vs Lead
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Bonus damage (Camo)**: +2 damage vs Camo → +4 damage vs Camo
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › DamageModifierForBloonState**: damage Additive 2 → damage Additive 4
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 12 → damage 15
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 12 → damage 15

### Level 19
*Shells can explode 7 times.*

- **Attack › Weapon › Projectile › On pierce used up**: count 6 → count 7

### Level 20
*MOAB Barrage shells, Main Gun, and Machine Gun do massively increased damage per hit.*

- **Attack › Weapon › Projectile › On pierce used up › Projectile (Explosion) › Damage**: damage 15 → damage 25
- **Attack (Machine Gun Attack) › Weapon › Projectile (MachineGunProjectile) › Damage**: damage 12 → damage 16
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsMoab) › Projectile (Explosion) › Damage**: damage 15 → damage 25
- **Ability (Armor Piercing Shells) › MutateProjectileOnAbility (ArmorPiercingShellsCeramic) › Projectile (Explosion) › Damage**: damage 15 → damage 25
- **Ability (MOAB Barrage)**: cooldown 60s → cooldown 30s
- **Ability (MOAB Barrage) › MoabBarrage › MoabBarrageBloonBehavior**: damage 600 → damage 1200
- new **Ability (MOAB Barrage) › MutateDamageOnAbility**: damage Increase 3 · target Damage Id DamageModel_Explosion_MainExplosionDamage

> [!abstract]- Full stats at level 20
> - **Tower** range 75
> - **ChurchillBaseRotation** rotation Speed 1
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.9s
>     - **Projectile** pierce ∞
>       - **Travel** speed 400 · lasts 0.5s
>       - **On pierce used up** pierce Interval 1 · count 7 · minimum Time Difference In Frames 3 · destroy Projectile yes
>         - **Projectile (Explosion)** pierce 20
>           - **Damage** damage 25 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Bonus damage (Fortified)** +4 damage vs Fortified
>           - **Bonus damage (Lead)** +4 damage vs Lead
>           - **Bonus damage (Camo)** +4 damage vs Camo
>           - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> - **Attack (Machine Gun Attack)** camo ✓
>   - **Weapon** cooldown 0.1s
>     - **Projectile (MachineGunProjectile)** pierce 1
>       - **Damage** damage 16 · can't damage Lead, Frozen
>       - **Bonus damage (Fortified)** +4 damage vs Fortified
>       - **Lifetime** lasts 0.1s
>       - **Bonus damage (Lead)** +4 damage vs Lead
>       - **Bonus damage (Camo)** +4 damage vs Camo
>       - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> - **Ability (Armor Piercing Shells)** cooldown 30s
>   - **MutateProjectileOnAbility (ArmorPiercingShellsMoab)** damage Increase 4
>     - **Bonus damage** +33 damage vs Moabs
>     - **Projectile (Explosion)** pierce 20
>       - **Damage** damage 25 · can't damage Black
>       - **Lifetime** lasts 0.1s
>       - **Bonus damage (Fortified)** +4 damage vs Fortified
>       - **Bonus damage (Lead)** +4 damage vs Lead
>       - **Bonus damage (Camo)** +4 damage vs Camo
>       - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
>   - **MutateProjectileOnAbility (ArmorPiercingShellsCeramic)** damage Increase 2
>     - **Bonus damage** +33 damage vs Ceramic
>     - **Projectile (Explosion)** pierce 20
>       - **Damage** damage 25 · can't damage Black
>       - **Lifetime** lasts 0.1s
>       - **Bonus damage (Fortified)** +4 damage vs Fortified
>       - **Bonus damage (Lead)** +4 damage vs Lead
>       - **Bonus damage (Camo)** +4 damage vs Camo
>       - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
>   - **MutateCreateProjectileOnExhaustPierceOnAbility** count Increase 2 · target CPOEPId CreateProjectileOnExhaustPierceModel_MainProjectileCPOEP
> - **Ability (MOAB Barrage)** cooldown 30s
>   - **MoabBarrage** duration Frames 528 · targets 10
>     - **MoabBarrageBloonBehavior** damage 1200 · ignore Immunity For Bloon Types true · initial Delay 0.5 · every 0.5 · missile Display Lifespan 1 · explosion Display Lifespan 2 · random Delay Max 0.3 · num Of Missiles 16
>   - **MutateDamageOnAbility** damage Increase 3 · target Damage Id DamageModel_Explosion_MainExplosionDamage
