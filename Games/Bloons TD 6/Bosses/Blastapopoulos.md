---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 17500
health_t5: 3000000
elite_health_t1: 43000
elite_health_t5: 35000000
speed: 1
---

# Blastapopoulos

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Blastapopoulos has Purple Bloon properties, and Monkey Towers and Heroes suffer from reduced range and slower ability cooldowns during the fight.
> At each Skull Blastapopoulos heats up and spews out Fireballs and Pyroclastic Rocks. Fireballs will target Towers and Heroes with pools of magma that prevent selling and ability cooldowns, and reduce tower range and attack speed even more. Pyroclastic Rocks land in a circle, blocking line of sight until they expire.
> Most projectile hits heat up Blastapopoulos, with fire, plasma, and lasers increasing heat even more, so use those at your own risk! Or you could use some Ice attacks to cool Blastapopoulos down! When the heat bar is completely filled, Blastapopoulos explodes in rage, briefly stunning all Monkeys and increasing ability cooldowns. The leftover heat causes most projectiles to burn up faster than normal.
> Blastapopoulos passively burns off Sticky Bomb and other damaging effects applied to them, reducing the length of damage over time.
> **Tier 1** 17,500 HP · **Tier 5** 3,000,000 HP · **Speed** 1 (0.04× red)
%% col-break:22 %%
![[BTD6 Blastapopoulos.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 17,500 | 1 | 43,000 | 1 |
| **2** | 65,000 | 1.05 | 270,000 | 1.05 |
| **3** | 300,000 | 1.1 | 1,700,000 | 1.1 |
| **4** | 650,000 | 1.15 | 7,000,000 | 1.15 |
| **5** | 3,000,000 | 1.25 | 35,000,000 | 1.25 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Blastapopoulos.png|100]]

> [!info]- Tier 1 · 17,500 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** bloon Properties 8 · max Health 17,500 · layer Number 1 · speed 1
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 1.5 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 1750 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 15 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 4 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Tier 2 · 65,000 HP
> **Changes**
> - Boss: max Health +47,500 (17,500→65,000)
> - Boss: speed +0.05 (1→1.05)
> - AbilityCooldownZone: multiplier −0.05 (-0.1→-0.15)
> - OverheatTrigger: max Heat Level +4750 (1750→6500)
> - OverheatTrigger: ice Heat Reduction +15 (15→30)
> - OverheatTrigger: ability Cooldown Heat Modifier +11 (4→15)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** bloon Properties 8 · max Health 65,000 · layer Number 1 · speed 1.05
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.15
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 1.5 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 6500 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 30 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 15 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Tier 3 · 300,000 HP
> **Changes**
> - Boss: max Health +235,000 (65,000→300,000)
> - Boss: speed +0.05 (1.05→1.1)
> - AbilityCooldownZone: multiplier −0.05 (-0.15→-0.2)
> - OverheatTrigger: max Heat Level +23,500 (6500→30,000)
> - OverheatTrigger: ice Heat Reduction +30 (30→60)
> - OverheatTrigger: ability Cooldown Heat Modifier +60 (15→75)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** bloon Properties 8 · max Health 300,000 · layer Number 1 · speed 1.1
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.2
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 1.5 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 30,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 60 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 75 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Tier 4 · 650,000 HP
> **Changes**
> - Boss: max Health +350,000 (300,000→650,000)
> - Boss: speed +0.05 (1.1→1.15)
> - AbilityCooldownZone: multiplier −0.05 (-0.2→-0.25)
> - FireballAction: stun Duration +0.5 (1.5→2)
> - OverheatTrigger: max Heat Level +35,000 (30,000→65,000)
> - OverheatTrigger: ice Heat Reduction +30 (60→90)
> - OverheatTrigger: ability Cooldown Heat Modifier +75 (75→150)
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** bloon Properties 8 · max Health 650,000 · layer Number 1 · speed 1.15
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.25
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 2 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 65,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 90 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 150 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Tier 5 · 3,000,000 HP
> **Changes**
> - Boss: max Health +2,350,000 (650,000→3,000,000)
> - Boss: speed +0.1 (1.15→1.25)
> - AbilityCooldownZone: multiplier −0.05 (-0.25→-0.3)
> - OverheatTrigger: max Heat Level +235,000 (65,000→300,000)
> - OverheatTrigger: ice Heat Reduction +30 (90→120)
> - OverheatTrigger: ability Cooldown Heat Modifier +600 (150→750)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** bloon Properties 8 · max Health 3,000,000 · layer Number 1 · speed 1.25
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.3
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8, 0.6, 0.4, 0.2
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 2 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 65 · rock Amount 6 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 300,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 10 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 120 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 750 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Blastapopoulos Elite.png|100]]

> [!info]- Elite 1 · 43,000 HP
> **Changes**
> - Boss: max Health +25,500 (17,500→43,000)
> - HealthPercentTrigger: percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> - FireballAction: stun Duration +0.5 (1.5→2)
> - CreatePropsOnBloonAction: rock Circle Radius −5 (65→60)
> - CreatePropsOnBloonAction: rock Amount +2 (6→8)
> - OverheatTrigger: ability Cooldown Addition +5 (10→15)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** bloon Properties 8 · max Health 43,000 · layer Number 1 · speed 1
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.1
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 2 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 60 · rock Amount 8 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 1750 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 15 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 15 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 4 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Elite 2 · 270,000 HP
> **Changes**
> - Boss: max Health +227,000 (43,000→270,000)
> - Boss: speed +0.05 (1→1.05)
> - AbilityCooldownZone: multiplier −0.05 (-0.1→-0.15)
> - OverheatTrigger: max Heat Level +4750 (1750→6500)
> - OverheatTrigger: ice Heat Reduction +15 (15→30)
> - OverheatTrigger: ability Cooldown Heat Modifier +11 (4→15)
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** bloon Properties 8 · max Health 270,000 · layer Number 1 · speed 1.05
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.15
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 2 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 60 · rock Amount 8 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 6500 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 15 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 30 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 15 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Elite 3 · 1,700,000 HP
> **Changes**
> - Boss: max Health +1,430,000 (270,000→1,700,000)
> - Boss: speed +0.05 (1.05→1.1)
> - AbilityCooldownZone: multiplier −0.05 (-0.15→-0.2)
> - OverheatTrigger: max Heat Level +23,500 (6500→30,000)
> - OverheatTrigger: ice Heat Reduction +30 (30→60)
> - OverheatTrigger: ability Cooldown Heat Modifier +60 (15→75)
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** bloon Properties 8 · max Health 1,700,000 · layer Number 1 · speed 1.1
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.2
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 2 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 60 · rock Amount 8 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 30,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 15 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 60 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 75 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Elite 4 · 7,000,000 HP
> **Changes**
> - Boss: max Health +5,300,000 (1,700,000→7,000,000)
> - Boss: speed +0.05 (1.1→1.15)
> - AbilityCooldownZone: multiplier −0.05 (-0.2→-0.25)
> - FireballAction: stun Duration +1 (2→3)
> - OverheatTrigger: max Heat Level +35,000 (30,000→65,000)
> - OverheatTrigger: ice Heat Reduction +30 (60→90)
> - OverheatTrigger: ability Cooldown Heat Modifier +75 (75→150)
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** bloon Properties 8 · max Health 7,000,000 · layer Number 1 · speed 1.15
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.25
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 3 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 60 · rock Amount 8 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 65,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 15 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 90 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 150 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

> [!info]- Elite 5 · 35,000,000 HP
> **Changes**
> - Boss: max Health ∞
> - Boss: speed +0.1 (1.15→1.25)
> - AbilityCooldownZone: multiplier −0.05 (-0.25→-0.3)
> - OverheatTrigger: max Heat Level +235,000 (65,000→300,000)
> - OverheatTrigger: ice Heat Reduction +30 (90→120)
> - OverheatTrigger: ability Cooldown Heat Modifier +600 (150→750)
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** bloon Properties 8 · max Health ∞ · layer Number 1 · speed 1.25
> > - **RangeReductionZone** range Multiplier -0.08
> > - **AbilityCooldownZone** multiplier -0.3
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **FireballAction** sounds e7a3d918fe2bddd4792b5ccba7fc8e26, a776ffad72d09614c8f9b08f925621ca · projectile Speed 0.5 · stun Duration 3 · magma Pool Duration 15 · magma Pool Radius 30 · rate Multiplier 1.5 · range Multiplier -0.2 · animation Curve Id BlastFireball · fireball Targetting Close, Far, Expensive · heat Percents 25, 50, 75, 100
> > - **CreatePropsOnBloonAction** rock Circle Radius 60 · rock Amount 8 · rock Duration 12 · rock Prop Id 30,441 · expire Effect Duration 0.5 · prop Scale 2
> > - **OverheatTrigger** sounds 755d36ad8be034740919393a87ff42e3 · max Heat Level 300,000 · heat Effect Cooldown 7 · heat Effect Duration 20 · immune Heat 2 · damaged Heat 1 · heat Idle Delay 2 · ability Cooldown Addition 15 · passive Heat Reduction 0.1 · idle Heat Reduction 0.2 · ice Heat Reduction 120 · projectile Burn Lifespan 0.2 · heat Decay Strength 20 · stun Duration 4 · ability Cooldown Heat Modifier 750 · ability Tower Filter IceMonkey, Mermonkey, Silas, DanDMonke · anim Trigger Id Overheat
> > - **AddHeatAction** heat Percent 0.25
> > - **WaitForSecondsAction** delay Time 2
> > - **SetSpeedPercentAction #2** revert yes
> > - **TimeTrigger** every 2
> > - **RemoveAllDotAction** effect Offset Y 5 · effect Lifespan 2
> > - **SetInvulnerableAction** set yes

%% col-end %%
