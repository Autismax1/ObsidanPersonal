---
tags:
  - btd6/hero
cost: 1000
cost_hard: 1080
xp_scale: 1.5
range: "global"
pierce: 1
cooldown: 1
camo: true
role: "Psionic Monkey"
---

# Psi

[[Bloons TD 6]] › [[Heroes]] · **Psionic Monkey** · game data v57.4

> [!summary] At a glance
> *A gifted monkey child, Psi uses only the power of the mind to destroy Bloons from the inside out.*
> **Cost** **$1,000** · E $850 · H $1,080 · I $1,200 · **XP to level 20** 320,340 (×1.5 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** global · **Damage** — · **Pierce** 1 · **Cooldown** 1s · **Camo** ✓

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 20
- **Attack** camo ✓ · range ∞ · attack Through Walls yes
  - **Weapon** cooldown 1s · animate On Main Attack yes
    - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
      - **FilterWithTags** inclusive yes
        - **FilterWithTags** inclusive yes
      - **Lifetime** lasts 0.1s
      - **Damage** can't damage Lead, Purple
    - **FilterWithTags** inclusive yes
    - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
      - **Damage** can't damage Lead, Purple
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Over any range or obstacle, Psi sets up deadly vibrations that completely destroy one Bloon at a time. Can target Camo. |
| 2 | 270 | The psionic vibrations destroy Bloons faster than normal. |
| 3 | 960 | Psychic Blast: Psi unleashes a wave of power that stuns nearby Bloons for a long time. |
| 4 | 2,460 | Psi's attack can hit another Bloon if very close to the targeted Bloon. |
| 5 | 5,250 | Attacks slightly faster. |
| 6 | 10,170 | Psi's powerful mind can penetrate through Lead Bloons. |
| 7 | 17,940 | Psychic Blast pulses twice. Psi can now destroy Ceramic Bloons. |
| 8 | 30,420 | Destructive Resonance causes Bloons destroyed by Psi's main attack to damage other Bloons nearby. |
| 9 | 44,490 | Split the Mind. Psi can now target two different Bloons at once. |
| 10 | 64,920 | Psionic Scream: Psi unleashes a silent scream that throws the Bloons into utter chaos. |
| 11 | 89,490 | Not even Purple Bloons can resist the power of Psi's mind attacks. |
| 12 | 111,090 | Psychic Blast pulses three times. |
| 13 | 136,065 | The psionic vibrations destroy Bloons even faster. |
| 14 | 158,475 | Psi's immense psychic power allows targeting and destruction of MOABs. |
| 15 | 183,045 | Destructive Resonance is more destructive. |
| 16 | 209,775 | The psionic vibrations destroy Bloons very fast. Psi can now target BFBs. |
| 17 | 238,665 | Split the Mind. Psi can now target three different Bloons at once. |
| 18 | 269,715 | Psi's attacks affect Bloons within a larger radius of the target Bloon. |
| 19 | 294,420 | Destructive Resonance is much much more destructive. |
| 20 | 320,340 | Psionic Scream holds and damages all Bloons on screen. Psi can now target DDTs and ZOMGs. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*The psionic vibrations destroy Bloons faster than normal.*

- no stat change in the model

### Level 3
*Psychic Blast: Psi unleashes a wave of power that stuns nearby Bloons for a long time.*

- new **Ability (Psychic Blast)**: cooldown 45s
- new **Ability (Psychic Blast) › Activates attack**: lasts 0.05s
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack)**: camo ✓ · attack Through Walls yes
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon)**: cooldown 2s
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon) › Projectile (PsychicBlastProjectile)**: pierce 200
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon) › Projectile (PsychicBlastProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon) › Projectile (PsychicBlastProjectile) › Slow**: layers 1 · lasts 6s
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon) › Projectile (PsychicBlastProjectile) › SlowModifierForTag**: tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
- new **Ability (Psychic Blast) › Activates attack › Attack (PsychicBlastAttack) › Weapon (PsychicBlastWeapon) › WeaponRateMin**: min 2

### Level 4
*Psi's attack can hit another Bloon if very close to the targeted Bloon.*

- new **Attack › Weapon › Projectile (BaseProjectile) › On hit**: pass On Collided With yes
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 1
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterWithTags**: inclusive yes
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterWithTags**: inclusive yes
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Damage**: can't damage Lead, Purple

### Level 5
*Attacks slightly faster.*

- **Attack › Weapon**: cooldown 1s → cooldown 0.85s

### Level 6
*Psi's powerful mind can penetrate through Lead Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 1 → pierce 2
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9 → if Cant Hit Bloon Properties 8
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple → can't damage Purple
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9 → if Cant Hit Bloon Properties 8
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple → can't damage Purple
- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Damage**: can't damage Lead, Purple → can't damage Purple
- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: can't damage Lead, Purple → can't damage Purple
- **Attack › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9 → if Cant Hit Bloon Properties 8
- **Attack › Filter › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple → can't damage Purple

### Level 7
*Psychic Blast pulses twice. Psi can now destroy Ceramic Bloons.*

- **Ability (Psychic Blast) › Activates attack**: lasts 0.05s → lasts 2.05s

### Level 8
*Destructive Resonance causes Bloons destroyed by Psi's main attack to damage other Bloons nearby.*

- no stat change in the model

### Level 9
*Split the Mind. Psi can now target two different Bloons at once.*

- new **Attack (Attack2)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Attack (Attack2) › Weapon**: cooldown 0.85s
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile)**: max pierce 1 · pierce 1
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › Lifetime**: lasts 0.1s
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit**: pass On Collided With yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 2
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**: can't damage Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**: can't damage Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Lifetime**: lasts 0.1s
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit**: pass On Collided With yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash)**: pierce 1
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Lifetime**: lasts 0.1s
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Damage**: can't damage Lead, Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Damage**: can't damage Purple
- new **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › Damage**: can't damage Purple
- new **Attack (Attack2) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack2) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Attack (Attack2) › Filter › FilterBloonIfDamageType › Damage**: can't damage Purple
- new **Attack (Attack2) › TargetEliteTargetting**: percentage Through Map 0.5

### Level 10
*Psionic Scream: Psi unleashes a silent scream that throws the Bloons into utter chaos.*

- new **Ability (Psionic Scream)**: cooldown 60s
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack)**: camo ✓ · attack Through Walls yes
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon)**: cooldown 99999s
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile)**: pierce 2000
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile) › FilterWithTags**: inclusive yes
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile) › Filter › FilterWithTags**: inclusive yes
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile) › PsiPsionicScream**: psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash)**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterWithTags**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterWithTags**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Lifetime**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › On hit › Projectile (BaseProjectileSplash) › Damage**

### Level 11
*Not even Purple Bloons can resist the power of Psi's mind attacks.*

- removed **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**
- removed **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**
- removed **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Damage**
- removed **Attack › Weapon › Projectile (BaseProjectile) › Damage**
- removed **Attack › Filter › FilterBloonIfDamageType**
- removed **Attack › Filter › FilterBloonIfDamageType › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterBloonIfDamageType › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterBloonIfDamageType › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Damage**
- removed **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › Damage**
- removed **Attack (Attack2) › Filter › FilterBloonIfDamageType**
- removed **Attack (Attack2) › Filter › FilterBloonIfDamageType › Damage**

### Level 12
*Psychic Blast pulses three times.*

- **Ability (Psychic Blast) › Activates attack**: lasts 2.05s → lasts 4.05s

### Level 13
*The psionic vibrations destroy Bloons even faster.*

- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 2 → pierce 3
- **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 2 → pierce 3

### Level 14
*Psi's immense psychic power allows targeting and destruction of MOABs.*

- no stat change in the model

### Level 15
*Destructive Resonance is more destructive.*

- no stat change in the model

### Level 16
*The psionic vibrations destroy Bloons very fast. Psi can now target BFBs.*

- no stat change in the model

### Level 17
*Split the Mind. Psi can now target three different Bloons at once.*

- new **Attack (Attack3)**: camo ✓ · range ∞ · attack Through Walls yes
- new **Attack (Attack3) › Weapon**: cooldown 0.85s
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile)**: max pierce 1 · pierce 1
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › FilterWithTags**: inclusive yes
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › Lifetime**: lasts 0.1s
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit**: pass On Collided With yes
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 3
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › FilterWithTags**: inclusive yes
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Filter › FilterWithTags**: inclusive yes
- new **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash) › Lifetime**: lasts 0.1s
- new **Attack (Attack3) › Filter › FilterWithTags**: inclusive yes

### Level 18
*Psi's attacks affect Bloons within a larger radius of the target Bloon.*

- **Attack › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 3 → pierce 5
- **Attack (Attack2) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 3 → pierce 5
- **Attack (Attack3) › Weapon › Projectile (BaseProjectile) › On hit › Projectile (BaseProjectileSplash)**: pierce 3 → pierce 5

### Level 19
*Destructive Resonance is much much more destructive.*

- no stat change in the model

### Level 20
*Psionic Scream holds and damages all Bloons on screen. Psi can now target DDTs and ZOMGs.*

- **Ability (Psionic Scream) › Activates attack › Attack (PsionicScreamAttack) › Weapon (PsionicScreamWeapon) › Projectile (PsionicScreamProjectile) › PsiPsionicScream**: psi Effect Chance 0.5 → psi Effect Chance 1

> [!abstract]- Full stats at level 20
> - **Tower** range 20
> - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.85s · animate On Main Attack yes
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
>       - **FilterWithTags** inclusive yes
>         - **FilterWithTags** inclusive yes
>       - **Lifetime** lasts 0.1s
>       - **On hit** pass On Collided With yes
>         - **Projectile (BaseProjectileSplash)** pierce 5
>           - **FilterWithTags** inclusive yes
>             - **FilterWithTags** inclusive yes
>           - **Lifetime** lasts 0.1s
>     - **FilterWithTags** inclusive yes
> - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.85s
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
>       - **FilterWithTags** inclusive yes
>         - **FilterWithTags** inclusive yes
>       - **Lifetime** lasts 0.1s
>       - **On hit** pass On Collided With yes
>         - **Projectile (BaseProjectileSplash)** pierce 5
>           - **FilterWithTags** inclusive yes
>             - **FilterWithTags** inclusive yes
>           - **Lifetime** lasts 0.1s
>     - **FilterWithTags** inclusive yes
>   - **TargetEliteTargetting** percentage Through Map 0.5
> - **Attack (Attack3)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.85s
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
>       - **FilterWithTags** inclusive yes
>         - **FilterWithTags** inclusive yes
>       - **Lifetime** lasts 0.1s
>       - **On hit** pass On Collided With yes
>         - **Projectile (BaseProjectileSplash)** pierce 5
>           - **FilterWithTags** inclusive yes
>             - **FilterWithTags** inclusive yes
>           - **Lifetime** lasts 0.1s
>     - **FilterWithTags** inclusive yes
> - **Ability (Psychic Blast)** cooldown 45s
>   - **Activates attack** lasts 4.05s
>     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
>       - **Weapon (PsychicBlastWeapon)** cooldown 2s
>         - **Projectile (PsychicBlastProjectile)** pierce 200
>           - **Lifetime** lasts 0.05s
>           - **Slow** layers 1 · lasts 6s
>           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
>         - **WeaponRateMin** min 2
> - **Ability (Psionic Scream)** cooldown 60s
>     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
>       - **Weapon (PsionicScreamWeapon)** cooldown 99999s
>         - **Projectile (PsionicScreamProjectile)** pierce 2000
>           - **FilterWithTags** inclusive yes
>             - **FilterWithTags** inclusive yes
>           - **Lifetime** lasts 0.05s
>           - **PsiPsionicScream** psi Effect Chance 1 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2
