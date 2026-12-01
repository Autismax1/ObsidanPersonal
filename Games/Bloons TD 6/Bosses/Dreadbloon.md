---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 7500
health_t5: 1000000
elite_health_t1: 15000
elite_health_t5: 12500000
speed: 1.25
---

# Dreadbloon

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Dreadbloon has Lead properties and reduces all incoming damage by 1.
> When each skull is reached, Dreadbloon grows a Ceramic Armor Shell and Dreadrock Bloons will begin spawning at the start of the track.
> When Dreadbloon appears, it is immune to Primary towers. At each skull, this immunity changes to a different tower type: Military, Magic, Support.
> Dreadrock Bloons and the Ceramic Armor Shell also have these immunities.
> Dreadrock Bloons have a Strong taunt, be careful what your towers are targeting!
> **Tier 1** 7,500 HP · **Tier 5** 1,000,000 HP · **Speed** 1.25 (0.05× red)
%% col-break:22 %%
![[BTD6 Dreadbloon.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 7,500 | 1.25 | 15,000 | 1.25 |
| **2** | 25,000 | 1.3 | 90,000 | 1.3 |
| **3** | 120,000 | 1.4 | 650,000 | 1.4 |
| **4** | 260,000 | 1.5 | 2,625,000 | 1.5 |
| **5** | 1,000,000 | 1.6 | 12,500,000 | 1.6 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Dreadbloon.png|100]]

> [!info]- Tier 1 · 7,500 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** bloon Properties 1 · max Health 7500 · layer Number 1 · speed 1.25
> > - **GenerateArmourAction** amount 3750 · speed Multiplier 0.3
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard1 · time Between Spawns 4 · inherit Immunity From Parent yes · initial Spawn Pack Size 5

> [!info]- Tier 2 · 25,000 HP
> **Changes**
> - Boss: max Health +17,500 (7500→25,000)
> - Boss: speed +0.05 (1.25→1.3)
> - new DamageReduction: amount 1
> - GenerateArmourAction: amount +8750 (3750→12,500)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonStandard1 → DreadRockBloonStandard2
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −1 (4→3)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +2 (5→7)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** bloon Properties 1 · max Health 25,000 · layer Number 1 · speed 1.3
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **GenerateArmourAction** amount 12,500 · speed Multiplier 0.3
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard2 · time Between Spawns 3 · inherit Immunity From Parent yes · initial Spawn Pack Size 7

> [!info]- Tier 3 · 120,000 HP
> **Changes**
> - Boss: max Health +95,000 (25,000→120,000)
> - Boss: speed +0.1 (1.3→1.4)
> - GenerateArmourAction: amount +47,500 (12,500→60,000)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonStandard2 → DreadRockBloonStandard3
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +3 (7→10)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** bloon Properties 1 · max Health 120,000 · layer Number 1 · speed 1.4
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **GenerateArmourAction** amount 60,000 · speed Multiplier 0.3
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard3 · time Between Spawns 3 · inherit Immunity From Parent yes · initial Spawn Pack Size 10

> [!info]- Tier 4 · 260,000 HP
> **Changes**
> - Boss: max Health +140,000 (120,000→260,000)
> - Boss: speed +0.1 (1.4→1.5)
> - GenerateArmourAction: amount +70,000 (60,000→130,000)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonStandard3 → DreadRockBloonStandard4
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (3→2.5)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +4 (10→14)
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** bloon Properties 1 · max Health 260,000 · layer Number 1 · speed 1.5
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **GenerateArmourAction** amount 130,000 · speed Multiplier 0.3
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard4 · time Between Spawns 2.5 · inherit Immunity From Parent yes · initial Spawn Pack Size 14

> [!info]- Tier 5 · 1,000,000 HP
> **Changes**
> - Boss: max Health +740,000 (260,000→1,000,000)
> - Boss: speed +0.1 (1.5→1.6)
> - GenerateArmourAction: amount +370,000 (130,000→500,000)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonStandard4 → DreadRockBloonStandard5
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (2.5→2)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +5 (14→19)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** bloon Properties 1 · max Health 1,000,000 · layer Number 1 · speed 1.6
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **GenerateArmourAction** amount 500,000 · speed Multiplier 0.3
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonStandard5 · time Between Spawns 2 · inherit Immunity From Parent yes · initial Spawn Pack Size 19

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Dreadbloon Elite.png|100]]

> [!info]- Elite 1 · 15,000 HP
> **Changes**
> - Boss: max Health +7500 (7500→15,000)
> - new DamageReduction: amount 1
> - HealthPercentTrigger: percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> - GenerateArmourAction: amount +1500 (3750→5250)
> - GenerateArmourAction: speed Multiplier +0.05 (0.3→0.35)
> - ApplyTowerSetImmunity: immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonStandard1 → DreadRockBloonElite1
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −1 (4→3)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** bloon Properties 1 · max Health 15,000 · layer Number 1 · speed 1.25
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **GenerateArmourAction** amount 5250 · speed Multiplier 0.35
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonElite1 · time Between Spawns 3 · inherit Immunity From Parent yes · initial Spawn Pack Size 5

> [!info]- Elite 2 · 90,000 HP
> **Changes**
> - Boss: max Health +75,000 (15,000→90,000)
> - Boss: speed +0.05 (1.25→1.3)
> - GenerateArmourAction: amount +26,250 (5250→31,500)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonElite1 → DreadRockBloonElite2
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (3→2.5)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +2 (5→7)
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** bloon Properties 1 · max Health 90,000 · layer Number 1 · speed 1.3
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **GenerateArmourAction** amount 31,500 · speed Multiplier 0.35
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonElite2 · time Between Spawns 2.5 · inherit Immunity From Parent yes · initial Spawn Pack Size 7

> [!info]- Elite 3 · 650,000 HP
> **Changes**
> - Boss: max Health +560,000 (90,000→650,000)
> - Boss: speed +0.1 (1.3→1.4)
> - GenerateArmourAction: amount +196,000 (31,500→227,500)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonElite2 → DreadRockBloonElite3
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (2.5→2)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +3 (7→10)
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** bloon Properties 1 · max Health 650,000 · layer Number 1 · speed 1.4
> > - **DamageReduction** amount 1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **GenerateArmourAction** amount 227,500 · speed Multiplier 0.35
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonElite3 · time Between Spawns 2 · inherit Immunity From Parent yes · initial Spawn Pack Size 10

> [!info]- Elite 4 · 2,625,000 HP
> **Changes**
> - Boss: max Health +1,975,000 (650,000→2,625,000)
> - Boss: speed +0.1 (1.4→1.5)
> - DamageReduction: amount +1 (1→2)
> - GenerateArmourAction: amount +691,250 (227,500→918,750)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonElite3 → DreadRockBloonElite4
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (2→1.5)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +4 (10→14)
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** bloon Properties 1 · max Health 2,625,000 · layer Number 1 · speed 1.5
> > - **DamageReduction** amount 2
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **GenerateArmourAction** amount 918,750 · speed Multiplier 0.35
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonElite4 · time Between Spawns 1.5 · inherit Immunity From Parent yes · initial Spawn Pack Size 14

> [!info]- Elite 5 · 12,500,000 HP
> **Changes**
> - Boss: max Health ∞
> - Boss: speed +0.1 (1.5→1.6)
> - DamageReduction: amount +1 (2→3)
> - GenerateArmourAction: amount +3,456,250 (918,750→4,375,000)
> - SpawnBloonsUntilArmourBreaksAction: bloon Type DreadRockBloonElite4 → DreadRockBloonElite5
> - SpawnBloonsUntilArmourBreaksAction: time Between Spawns −0.5 (1.5→1)
> - SpawnBloonsUntilArmourBreaksAction: initial Spawn Pack Size +5 (14→19)
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** bloon Properties 1 · max Health ∞ · layer Number 1 · speed 1.6
> > - **DamageReduction** amount 3
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **GenerateArmourAction** amount 4,375,000 · speed Multiplier 0.35
> > - **ApplyTowerSetImmunity** immunities Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8, Phase1, 1, Phase2, 2, Phase3, 4, Phase4, 8
> > - **SpawnBloonsUntilArmourBreaksAction** bloon Type DreadRockBloonElite5 · time Between Spawns 1 · inherit Immunity From Parent yes · initial Spawn Pack Size 19

%% col-end %%
