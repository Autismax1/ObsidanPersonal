---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 3800000
elite_health_t1: 95000
elite_health_t5: 65000000
speed: 2
---

# Diamondback

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Diamondback has multiple segments and regularly spits Bloons forwards on the track.
> Diamondback's head blocks projectiles from piercing through to its body.
> The Rattle Tail is shielded from damage, break through the shield to stun and debuff Diamondback temporarily!
> Diamondback releases Diamond Bloons that only take 1 damage at a time.
> When each skull is reached, Diamondback sheds a middle segment, spawns many Bloons and regenerates the Rattle Tail shield.
> **Tier 1** 20,000 HP · **Tier 5** 3,800,000 HP · **Speed** 2 (0.08× red)
%% col-break:22 %%
![[BTD6 Diamondback.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 20,000 | 2 | 95,000 | 2 |
| **2** | 95,000 | 2 | 550,000 | 2 |
| **3** | 444,000 | 2 | 4,000,000 | 2 |
| **4** | 900,000 | 2 | 15,000,000 | 2 |
| **5** | 3,800,000 | 2 | 65,000,000 | 2 |

**Other parts in the data**: DiamondbackDiamondBloon, DiamondbackHead, DiamondbackMiddle, DiamondbackTail

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Diamondback.png|100]]

> [!info]- Tier 1 · 20,000 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** is Invulnerable yes · max Health 20,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead1 · middle Segment Bloon Id DiamondbackMiddle1 · tail Segment Bloon Id DiamondbackTail1 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **SpawnBloonsAction** bloon Type Blue · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Yellow · spawn Count 8 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Zebra · spawn Count 8 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type CeramicFortified · spawn Count 1 · spawn Over Time 2 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 2 · 95,000 HP
> **Changes**
> - Boss: max Health +75,000 (20,000→95,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHead1 → DiamondbackHead2
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddle1 → DiamondbackMiddle2
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTail1 → DiamondbackTail2
> - SpawnBloonsAction: bloon Type Blue → Zebra
> - SpawnBloonsAction: spawn Count −6 (10→4)
> - SpawnBloonsAction #2: bloon Type Yellow → Rainbow
> - SpawnBloonsAction #2: spawn Count −6 (8→2)
> - SpawnBloonsAction #3: spawn Count +2 (8→10)
> - SpawnBloonsAction #4: spawn Count +2 (1→3)
> - SpawnBloonsAction #4: spawn Dist Ahead −10 (20→10)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** is Invulnerable yes · max Health 95,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead2 · middle Segment Bloon Id DiamondbackMiddle2 · tail Segment Bloon Id DiamondbackTail2 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **SpawnBloonsAction** bloon Type Zebra · spawn Count 4 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Rainbow · spawn Count 2 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Zebra · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type CeramicFortified · spawn Count 3 · spawn Over Time 2 · spawn Dist Ahead 10 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 3 · 444,000 HP
> **Changes**
> - Boss: max Health +349,000 (95,000→444,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHead2 → DiamondbackHead3
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddle2 → DiamondbackMiddle3
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTail2 → DiamondbackTail3
> - SpawnBloonsAction: bloon Type Zebra → Rainbow
> - SpawnBloonsAction: spawn Count +1 (4→5)
> - SpawnBloonsAction #2: bloon Type Rainbow → CeramicFortified
> - SpawnBloonsAction #3: bloon Type Zebra → Rainbow
> - SpawnBloonsAction #3: spawn Count +5 (10→15)
> - SpawnBloonsAction #4: spawn Count +2 (3→5)
> - SpawnBloonsAction #4: spawn Dist Ahead +10 (10→20)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** is Invulnerable yes · max Health 444,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead3 · middle Segment Bloon Id DiamondbackMiddle3 · tail Segment Bloon Id DiamondbackTail3 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **SpawnBloonsAction** bloon Type Rainbow · spawn Count 5 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type CeramicFortified · spawn Count 2 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Rainbow · spawn Count 15 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type CeramicFortified · spawn Count 5 · spawn Over Time 2 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 4 · 900,000 HP
> **Changes**
> - Boss: max Health +456,000 (444,000→900,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHead3 → DiamondbackHead4
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddle3 → DiamondbackMiddle4
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTail3 → DiamondbackTail4
> - SpawnBloonsAction: bloon Type Rainbow → Ceramic
> - SpawnBloonsAction #2: spawn Count +1 (2→3)
> - SpawnBloonsAction #3: bloon Type Rainbow → CeramicFortified
> - SpawnBloonsAction #3: spawn Count −7 (15→8)
> - SpawnBloonsAction #4: bloon Type CeramicFortified → Moab
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** is Invulnerable yes · max Health 900,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead4 · middle Segment Bloon Id DiamondbackMiddle4 · tail Segment Bloon Id DiamondbackTail4 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **SpawnBloonsAction** bloon Type Ceramic · spawn Count 5 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type CeramicFortified · spawn Count 3 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type CeramicFortified · spawn Count 8 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type Moab · spawn Count 5 · spawn Over Time 2 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 5 · 3,800,000 HP
> **Changes**
> - Boss: max Health +2,900,000 (900,000→3,800,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHead4 → DiamondbackHead5
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddle4 → DiamondbackMiddle5
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTail4 → DiamondbackTail5
> - SpawnBloonsAction: spawn Count +10 (5→15)
> - SpawnBloonsAction #2: bloon Type CeramicFortified → DiamondbackDiamondBloon5
> - SpawnBloonsAction #2: spawn Count +2 (3→5)
> - SpawnBloonsAction #3: bloon Type CeramicFortified → Moab
> - SpawnBloonsAction #3: spawn Count +2 (8→10)
> - SpawnBloonsAction #4: bloon Type Moab → DiamondbackDiamondBloon5
> - SpawnBloonsAction #4: spawn Count −2 (5→3)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** is Invulnerable yes · max Health 3,800,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHead5 · middle Segment Bloon Id DiamondbackMiddle5 · tail Segment Bloon Id DiamondbackTail5 · num Of Middle Segments 5 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **SpawnBloonsAction** bloon Type Ceramic · spawn Count 15 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloon5 · spawn Count 5 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Moab · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloon5 · spawn Count 3 · spawn Over Time 2 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Diamondback Elite.png|100]]

> [!info]- Elite 1 · 95,000 HP
> **Changes**
> - Boss: max Health +75,000 (20,000→95,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHead1 → DiamondbackHeadElite1
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddle1 → DiamondbackMiddleElite1
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTail1 → DiamondbackTailElite1
> - DiamondbackBehavior: num Of Middle Segments +2 (5→7)
> - HealthPercentTrigger: percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> - SpawnBloonsAction: bloon Type Blue → Moab
> - SpawnBloonsAction: spawn Count −5 (10→5)
> - SpawnBloonsAction #2: bloon Type Yellow → DiamondbackDiamondBloonElite1
> - SpawnBloonsAction #2: spawn Count −6 (8→2)
> - SpawnBloonsAction #2: spawn Over Time +2.5 (0.5→3)
> - SpawnBloonsAction #3: bloon Type Zebra → Bfb
> - SpawnBloonsAction #3: spawn Count +2 (8→10)
> - SpawnBloonsAction #4: bloon Type CeramicFortified → DiamondbackDiamondBloonElite1
> - SpawnBloonsAction #4: spawn Count +1 (1→2)
> - SpawnBloonsAction #4: spawn Over Time −1.5 (2→0.5)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** is Invulnerable yes · max Health 95,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHeadElite1 · middle Segment Bloon Id DiamondbackMiddleElite1 · tail Segment Bloon Id DiamondbackTailElite1 · num Of Middle Segments 7 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Moab · spawn Count 5 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloonElite1 · spawn Count 2 · spawn Over Time 3 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Bfb · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloonElite1 · spawn Count 2 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 2 · 550,000 HP
> **Changes**
> - Boss: max Health +455,000 (95,000→550,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHeadElite1 → DiamondbackHeadElite2
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddleElite1 → DiamondbackMiddleElite2
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTailElite1 → DiamondbackTailElite2
> - SpawnBloonsAction: spawn Count +5 (5→10)
> - SpawnBloonsAction #2: bloon Type DiamondbackDiamondBloonElite1 → DiamondbackDiamondBloonElite2
> - SpawnBloonsAction #2: spawn Count +3 (2→5)
> - SpawnBloonsAction #2: spawn Over Time −2.5 (3→0.5)
> - SpawnBloonsAction #3: bloon Type Bfb → MoabFortified
> - SpawnBloonsAction #3: spawn Count +5 (10→15)
> - SpawnBloonsAction #4: bloon Type DiamondbackDiamondBloonElite1 → DiamondbackDiamondBloonElite2
> - SpawnBloonsAction #4: spawn Count +2 (2→4)
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** is Invulnerable yes · max Health 550,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHeadElite2 · middle Segment Bloon Id DiamondbackMiddleElite2 · tail Segment Bloon Id DiamondbackTailElite2 · num Of Middle Segments 7 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Moab · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloonElite2 · spawn Count 5 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type MoabFortified · spawn Count 15 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloonElite2 · spawn Count 4 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 3 · 4,000,000 HP
> **Changes**
> - Boss: max Health +3,450,000 (550,000→4,000,000)
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHeadElite2 → DiamondbackHeadElite3
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddleElite2 → DiamondbackMiddleElite3
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTailElite2 → DiamondbackTailElite3
> - SpawnBloonsAction: bloon Type Moab → MoabFortified
> - SpawnBloonsAction: spawn Count +5 (10→15)
> - SpawnBloonsAction #2: bloon Type DiamondbackDiamondBloonElite2 → DiamondbackDiamondBloonElite3
> - SpawnBloonsAction #2: spawn Count +15 (5→20)
> - SpawnBloonsAction #3: bloon Type MoabFortified → Bfb
> - SpawnBloonsAction #3: spawn Count +5 (15→20)
> - SpawnBloonsAction #4: bloon Type DiamondbackDiamondBloonElite2 → DiamondbackDiamondBloonElite3
> - SpawnBloonsAction #4: spawn Count +2 (4→6)
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** is Invulnerable yes · max Health 4,000,000 · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHeadElite3 · middle Segment Bloon Id DiamondbackMiddleElite3 · tail Segment Bloon Id DiamondbackTailElite3 · num Of Middle Segments 7 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type MoabFortified · spawn Count 15 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloonElite3 · spawn Count 20 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Bfb · spawn Count 20 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloonElite3 · spawn Count 6 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 4 · 15,000,000 HP
> **Changes**
> - Boss: max Health ∞
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHeadElite3 → DiamondbackHeadElite4
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddleElite3 → DiamondbackMiddleElite4
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTailElite3 → DiamondbackTailElite4
> - SpawnBloonsAction: bloon Type MoabFortified → Bfb
> - SpawnBloonsAction: spawn Count +5 (15→20)
> - SpawnBloonsAction #2: bloon Type DiamondbackDiamondBloonElite3 → DiamondbackDiamondBloonElite4
> - SpawnBloonsAction #2: spawn Count +5 (20→25)
> - SpawnBloonsAction #3: spawn Count +20 (20→40)
> - SpawnBloonsAction #4: bloon Type DiamondbackDiamondBloonElite3 → DiamondbackDiamondBloonElite4
> - SpawnBloonsAction #4: spawn Count +4 (6→10)
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** is Invulnerable yes · max Health ∞ · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHeadElite4 · middle Segment Bloon Id DiamondbackMiddleElite4 · tail Segment Bloon Id DiamondbackTailElite4 · num Of Middle Segments 7 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Bfb · spawn Count 20 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloonElite4 · spawn Count 25 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type Bfb · spawn Count 40 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloonElite4 · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 5 · 65,000,000 HP
> **Changes**
> - Boss: max Health ∞
> - DiamondbackBehavior: head Segment Bloon Id DiamondbackHeadElite4 → DiamondbackHeadElite5
> - DiamondbackBehavior: middle Segment Bloon Id DiamondbackMiddleElite4 → DiamondbackMiddleElite5
> - DiamondbackBehavior: tail Segment Bloon Id DiamondbackTailElite4 → DiamondbackTailElite5
> - SpawnBloonsAction: bloon Type Bfb → BfbFortified
> - SpawnBloonsAction #2: bloon Type DiamondbackDiamondBloonElite4 → DiamondbackDiamondBloonElite5
> - SpawnBloonsAction #2: spawn Count +15 (25→40)
> - SpawnBloonsAction #3: bloon Type Bfb → BfbFortified
> - SpawnBloonsAction #3: spawn Count −10 (40→30)
> - SpawnBloonsAction #4: bloon Type DiamondbackDiamondBloonElite4 → DiamondbackDiamondBloonElite5
> - SpawnBloonsAction #4: spawn Count +5 (10→15)
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** is Invulnerable yes · max Health ∞ · layer Number 1 · speed 2
> > - **DiamondbackBehavior** head Segment Bloon Id DiamondbackHeadElite5 · middle Segment Bloon Id DiamondbackMiddleElite5 · tail Segment Bloon Id DiamondbackTailElite5 · num Of Middle Segments 7 · segment Spacing 22 · extra Head Spacing 10 · tail Shield Regenerate Time 60 · tail Shield Broken Action Id TailShieldBroken · tail Shield Regenerate Action Id TailShieldRegenerate · skull Invulnerable Time 3 · bloon Bleed Health Percent 0.01 · skull Action Id Skull · tail Shield Damage States TailFortified4, TailFortified3, TailFortified2, TailFortified1 · tail Shield Max Health Percent 0.1 · tail Damage Multiplier 2 · play Intro yes
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type BfbFortified · spawn Count 20 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type DiamondbackDiamondBloonElite5 · spawn Count 40 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type BfbFortified · spawn Count 30 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type DiamondbackDiamondBloonElite5 · spawn Count 15 · spawn Over Time 0.5 · spawn Dist Ahead 20 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

%% col-end %%
