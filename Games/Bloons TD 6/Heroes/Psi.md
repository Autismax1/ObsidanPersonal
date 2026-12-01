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

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *A gifted monkey child, Psi uses only the power of the mind to destroy Bloons from the inside out.*
> **Cost** **$1,000** · E $850 · H $1,080 · I $1,200 · **XP to level 20** 320,340 (×1.5 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** global · **Damage** — · **Pierce** 1 · **Cooldown** 1s · **Camo** ✓
%% col-break:22 %%
![[BTD6 Psi.png|180]]
%% col-end %%

## Stats by level

Main attack only; open a level card below for everything. XP is the total from level 1, before Monkey Knowledge. Terms: [[Reading Stat Blocks]].

| Lvl | XP | Damage | Pierce | Cooldown (s) | Range | Camo | What it adds |
|---|---|---|---|---|---|---|---|
| **1** | 0 | — | 1 | 1 | global | ✓ | Over any range or obstacle, Psi sets up deadly vibrations that completely destroy one Bloon at a time. Can target Camo. |
| **2** | 270 | — | 1 | 1 | global | ✓ | The psionic vibrations destroy Bloons faster than normal. |
| **3** | 960 | — | 1 | 1 | global | ✓ | Psychic Blast: Psi unleashes a wave of power that stuns nearby Bloons for a long time. |
| **4** | 2,460 | — | — | 1 | global | ✓ | Psi's attack can hit another Bloon if very close to the targeted Bloon. |
| **5** | 5,250 | — | — | 0.85 | global | ✓ | Attacks slightly faster. |
| **6** | 10,170 | — | — | 0.85 | global | ✓ | Psi's powerful mind can penetrate through Lead Bloons. |
| **7** | 17,940 | — | — | 0.85 | global | ✓ | Psychic Blast pulses twice. Psi can now destroy Ceramic Bloons. |
| **8** | 30,420 | — | — | 0.85 | global | ✓ | Destructive Resonance causes Bloons destroyed by Psi's main attack to damage other Bloons nearby. |
| **9** | 44,490 | — | — | 0.85 | global | ✓ | Split the Mind. Psi can now target two different Bloons at once. |
| **10** | 64,920 | — | — | 0.85 | global | ✓ | Psionic Scream: Psi unleashes a silent scream that throws the Bloons into utter chaos. |
| **11** | 89,490 | — | — | 0.85 | global | ✓ | Not even Purple Bloons can resist the power of Psi's mind attacks. |
| **12** | 111,090 | — | — | 0.85 | global | ✓ | Psychic Blast pulses three times. |
| **13** | 136,065 | — | — | 0.85 | global | ✓ | The psionic vibrations destroy Bloons even faster. |
| **14** | 158,475 | — | — | 0.85 | global | ✓ | Psi's immense psychic power allows targeting and destruction of MOABs. |
| **15** | 183,045 | — | — | 0.85 | global | ✓ | Destructive Resonance is more destructive. |
| **16** | 209,775 | — | — | 0.85 | global | ✓ | The psionic vibrations destroy Bloons very fast. Psi can now target BFBs. |
| **17** | 238,665 | — | — | 0.85 | global | ✓ | Split the Mind. Psi can now target three different Bloons at once. |
| **18** | 269,715 | — | — | 0.85 | global | ✓ | Psi's attacks affect Bloons within a larger radius of the target Bloon. |
| **19** | 294,420 | — | — | 0.85 | global | ✓ | Destructive Resonance is much much more destructive. |
| **20** | 320,340 | — | — | 0.85 | global | ✓ | Psionic Scream holds and damages all Bloons on screen. Psi can now target DDTs and ZOMGs. |

## Levels

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
> [!info]- Level 1 · 0 XP
> *Over any range or obstacle, Psi sets up deadly vibrations that completely destroy one Bloon at a time. Can target Camo.*
> XP for this level 0 · total 0
>
> > [!abstract]- Full stats level 1
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 1s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **Damage** can't damage Lead, Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >       - **Damage** can't damage Lead, Purple

> [!info]- Level 2 · 270 XP
> *The psionic vibrations destroy Bloons faster than normal.*
> XP for this level 270 · total 270
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 2
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 1s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **Damage** can't damage Lead, Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >       - **Damage** can't damage Lead, Purple

> [!info]- Level 3 · 960 XP
> *Psychic Blast: Psi unleashes a wave of power that stuns nearby Bloons for a long time.*
> XP for this level 690 · total 960
>
> **Changes**
> - new Ability (Psychic Blast): cooldown 45s
> - new Activates attack: lasts 0.05s
> - new Attack (PsychicBlastAttack): camo ✓ · attack Through Walls yes
> - new Weapon (PsychicBlastWeapon): cooldown 2s
> - new Projectile (PsychicBlastProjectile): pierce 200
> - new Lifetime: lasts 0.05s
> - new Slow: layers 1 · lasts 6s
> - new SlowModifierForTag: tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> - new WeaponRateMin: min 2
>
> > [!abstract]- Full stats level 3
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 1s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **Damage** can't damage Lead, Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >       - **Damage** can't damage Lead, Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 0.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 4 · 2,460 XP
> *Psi's attack can hit another Bloon if very close to the targeted Bloon.*
> XP for this level 1,500 · total 2,460
>
> **Changes**
> - new On hit: pass On Collided With yes
> - new Projectile (BaseProjectileSplash): pierce 1
> - new FilterWithTags: inclusive yes
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 9
> - new Damage: can't damage Lead, Purple
> - new Lifetime: lasts 0.1s
>
> > [!abstract]- Full stats level 4
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 1s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 1
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >             - **Damage** can't damage Lead, Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >               - **Damage** can't damage Lead, Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Lead, Purple
> >       - **Damage** can't damage Lead, Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >       - **Damage** can't damage Lead, Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 0.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 5 · 5,250 XP
> *Attacks slightly faster.*
> XP for this level 2,790 · total 5,250
>
> **Changes**
> - cooldown -15% (1→0.85s)
>
> > [!abstract]- Full stats level 5
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 1
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >             - **Damage** can't damage Lead, Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >               - **Damage** can't damage Lead, Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Lead, Purple
> >       - **Damage** can't damage Lead, Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >       - **Damage** can't damage Lead, Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 0.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 6 · 10,170 XP
> *Psi's powerful mind can penetrate through Lead Bloons.*
> XP for this level 4,920 · total 10,170
>
> **Changes**
> - Projectile (BaseProjectileSplash): pierce +1 (1→2)
> - FilterBloonIfDamageType: if Cant Hit Bloon Properties −1 (9→8)
> - can't damage Purple
>
> > [!abstract]- Full stats level 6
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 0.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 7 · 17,940 XP
> *Psychic Blast pulses twice. Psi can now destroy Ceramic Bloons.*
> XP for this level 7,770 · total 17,940
>
> **Changes**
> - Activates attack: lifespan +2 (0.05→2.05)
>
> > [!abstract]- Full stats level 7
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 2.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
> [!info]- Level 8 · 30,420 XP
> *Destructive Resonance causes Bloons destroyed by Psi's main attack to damage other Bloons nearby.*
> XP for this level 12,480 · total 30,420
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 8
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 2.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 9 · 44,490 XP
> *Split the Mind. Psi can now target two different Bloons at once.*
> XP for this level 14,070 · total 44,490
>
> **Changes**
> - new Attack (Attack2): camo ✓ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 0.85s
> - new Projectile (BaseProjectile): max pierce 1 · pierce 1
> - new FilterWithTags: inclusive yes
> - new Lifetime: lasts 0.1s
> - new On hit: pass On Collided With yes
> - new Projectile (BaseProjectileSplash): pierce 2
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 8
> - new Damage: can't damage Purple
> - new Projectile (BaseProjectileSplash): pierce 1
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 9
> - new Damage: can't damage Lead, Purple
> - new TargetEliteTargetting: percentage Through Map 0.5
>
> > [!abstract]- Full stats level 9
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **On hit** pass On Collided With yes
> >             - **Projectile (BaseProjectileSplash)** pierce 1
> >               - **FilterWithTags** inclusive yes
> >               - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >                 - **Damage** can't damage Lead, Purple
> >                 - **FilterWithTags** inclusive yes
> >                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
> >                   - **Damage** can't damage Lead, Purple
> >               - **Lifetime** lasts 0.1s
> >               - **Damage** can't damage Lead, Purple
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 2.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2

> [!info]- Level 10 · 64,920 XP
> *Psionic Scream: Psi unleashes a silent scream that throws the Bloons into utter chaos.*
> XP for this level 20,430 · total 64,920
>
> **Changes**
> - new Ability (Psionic Scream): cooldown 60s
> - new Attack (PsionicScreamAttack): camo ✓ · attack Through Walls yes
> - new Weapon (PsionicScreamWeapon): cooldown 99,999s
> - new Projectile (PsionicScreamProjectile): pierce 2000
> - new FilterWithTags: inclusive yes
> - new Lifetime: lasts 0.05s
> - new PsiPsionicScream: psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2
> - loses On hit
> - loses Projectile (BaseProjectileSplash)
> - loses FilterWithTags
> - loses FilterBloonIfDamageType
> - loses Damage
> - loses Lifetime
>
> > [!abstract]- Full stats level 10
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >             - **Damage** can't damage Purple
> >             - **FilterWithTags** inclusive yes
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >               - **Damage** can't damage Purple
> >           - **Lifetime** lasts 0.1s
> >           - **Damage** can't damage Purple
> >       - **Damage** can't damage Purple
> >     - **FilterWithTags** inclusive yes
> >     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> >       - **Damage** can't damage Purple
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 2.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 11 · 89,490 XP
> *Not even Purple Bloons can resist the power of Psi's mind attacks.*
> XP for this level 24,570 · total 89,490
>
> **Changes**
> - loses FilterBloonIfDamageType
> - loses Damage
>
> > [!abstract]- Full stats level 11
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 2.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 12 · 111,090 XP
> *Psychic Blast pulses three times.*
> XP for this level 21,600 · total 111,090
>
> **Changes**
> - Activates attack: lifespan +2 (2.05→4.05)
>
> > [!abstract]- Full stats level 12
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 2
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 13 · 136,065 XP
> *The psionic vibrations destroy Bloons even faster.*
> XP for this level 24,975 · total 136,065
>
> **Changes**
> - Projectile (BaseProjectileSplash): pierce +1 (2→3)
>
> > [!abstract]- Full stats level 13
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 14 · 158,475 XP
> *Psi's immense psychic power allows targeting and destruction of MOABs.*
> XP for this level 22,410 · total 158,475
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 14
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
> [!info]- Level 15 · 183,045 XP
> *Destructive Resonance is more destructive.*
> XP for this level 24,570 · total 183,045
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 15
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 16 · 209,775 XP
> *The psionic vibrations destroy Bloons very fast. Psi can now target BFBs.*
> XP for this level 26,730 · total 209,775
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 16
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 17 · 238,665 XP
> *Split the Mind. Psi can now target three different Bloons at once.*
> XP for this level 28,890 · total 238,665
>
> **Changes**
> - new Attack (Attack3): camo ✓ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 0.85s
> - new Projectile (BaseProjectile): max pierce 1 · pierce 1
> - new FilterWithTags: inclusive yes
> - new Lifetime: lasts 0.1s
> - new On hit: pass On Collided With yes
> - new Projectile (BaseProjectileSplash): pierce 3
>
> > [!abstract]- Full stats level 17
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Attack (Attack3)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 3
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 18 · 269,715 XP
> *Psi's attacks affect Bloons within a larger radius of the target Bloon.*
> XP for this level 31,050 · total 269,715
>
> **Changes**
> - Projectile (BaseProjectileSplash): pierce +2 (3→5)
>
> > [!abstract]- Full stats level 18
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Attack (Attack3)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 19 · 294,420 XP
> *Destructive Resonance is much much more destructive.*
> XP for this level 24,705 · total 294,420
>
> **Changes**
> - none in the model
>
> > [!abstract]- Full stats level 19
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Attack (Attack3)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 0.5 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

> [!info]- Level 20 · 320,340 XP
> *Psionic Scream holds and damages all Bloons on screen. Psi can now target DDTs and ZOMGs.*
> XP for this level 25,920 · total 320,340
>
> **Changes**
> - PsiPsionicScream: psi Effect Chance +0.5 (0.5→1)
>
> > [!abstract]- Full stats level 20
> > - **Tower** range 20
> > - **Attack** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s · animate On Main Attack yes
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Attack (Attack2)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> >   - **TargetEliteTargetting** percentage Through Map 0.5
> > - **Attack (Attack3)** camo ✓ · range ∞ · attack Through Walls yes
> >   - **Weapon** cooldown 0.85s
> >     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
> >       - **FilterWithTags** inclusive yes
> >         - **FilterWithTags** inclusive yes
> >       - **Lifetime** lasts 0.1s
> >       - **On hit** pass On Collided With yes
> >         - **Projectile (BaseProjectileSplash)** pierce 5
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.1s
> >     - **FilterWithTags** inclusive yes
> > - **Ability (Psychic Blast)** cooldown 45s
> >   - **Activates attack** lasts 4.05s
> >     - **Attack (PsychicBlastAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsychicBlastWeapon)** cooldown 2s
> >         - **Projectile (PsychicBlastProjectile)** pierce 200
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 1 · lasts 6s
> >           - **SlowModifierForTag** tag Moabs · slow Id Stun:Strong:PsychicBlast · slow Multiplier 1 · lifespan Override 1.5
> >         - **WeaponRateMin** min 2
> > - **Ability (Psionic Scream)** cooldown 60s
> >     - **Attack (PsionicScreamAttack)** camo ✓ · attack Through Walls yes
> >       - **Weapon (PsionicScreamWeapon)** cooldown 99,999s
> >         - **Projectile (PsionicScreamProjectile)** pierce 2000
> >           - **FilterWithTags** inclusive yes
> >             - **FilterWithTags** inclusive yes
> >           - **Lifetime** lasts 0.05s
> >           - **PsiPsionicScream** psi Effect Chance 1 · distract Distance Min 100 · distract Distance Max 250 · speed Multiplier 2

%% col-end %%
