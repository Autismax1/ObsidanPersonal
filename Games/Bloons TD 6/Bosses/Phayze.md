---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 9500
health_t5: 1450000
elite_health_t1: 19000
elite_health_t5: 15500000
speed: 0.800000011920929
---

# Phayze

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Phayze has the Camo property and a Reality Shield that increases its speed while the Shield is active.
> When each skull is reached, Phayze rebuilds the Reality Shield and warps forward, opening a tear in the fabric of reality allowing Bloons to spawn further along the track.
> Skulls also trigger a slow aura around Phayze, reducing the attack speed of all Monkey Towers.
> Phayze triggers Radar Jam every 24 seconds, disabling Camo-seeing buffs as well as restoring its Camo property if it has been stripped.
> Radar Jam also pulls Bloons to Phayze's location and grants them the Camo property.
> **Tier 1** 9,500 HP · **Tier 5** 1,450,000 HP · **Speed** 0.8 (0.032× red)
%% col-break:22 %%
![[BTD6 Phayze.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 9,500 | 0.8 | 19,000 | 0.8 |
| **2** | 35,000 | 0.8 | 110,000 | 0.8 |
| **3** | 160,000 | 0.8 | 770,000 | 0.8 |
| **4** | 350,000 | 0.8 | 3,100,000 | 0.8 |
| **5** | 1,450,000 | 0.8 | 15,500,000 | 0.8 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Phayze.png|100]]

> [!info]- Tier 1 · 9,500 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** max Health 9500 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 2375
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.3 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Tier 2 · 35,000 HP
> **Changes**
> - Boss: max Health +25,500 (9500→35,000)
> - GenerateShieldAction: amount +6375 (2375→8750)
> - PhayzeBehavior: shield Speed Boost +0.05 (1.3→1.35)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** max Health 35,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 8750
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.35 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Tier 3 · 160,000 HP
> **Changes**
> - Boss: max Health +125,000 (35,000→160,000)
> - GenerateShieldAction: amount +31,250 (8750→40,000)
> - PhayzeBehavior: shield Speed Boost +0.05 (1.35→1.4)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** max Health 160,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 40,000
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.4 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Tier 4 · 350,000 HP
> **Changes**
> - Boss: max Health +190,000 (160,000→350,000)
> - GenerateShieldAction: amount +47,500 (40,000→87,500)
> - PhayzeBehavior: shield Speed Boost +0.05 (1.4→1.45)
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** max Health 350,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 87,500
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.45 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Tier 5 · 1,450,000 HP
> **Changes**
> - Boss: max Health +1,100,000 (350,000→1,450,000)
> - GenerateShieldAction: amount +275,000 (87,500→362,500)
> - PhayzeBehavior: shield Speed Boost +0.05 (1.45→1.5)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** max Health 1,450,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 362,500
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2 · shield Speed Boost 1.5 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Phayze Elite.png|100]]

> [!info]- Elite 1 · 19,000 HP
> **Changes**
> - Boss: max Health +9500 (9500→19,000)
> - HealthPercentTrigger: percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> - GenerateShieldAction: amount +2375 (2375→4750)
> - PhayzeBehavior: power Levels 1.1, 1.15, 1.2, 1.25, 1.3
> - PhayzeBehavior: shield Speed Boost +0.15 (1.3→1.45)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** max Health 19,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 4750
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2, 1.25, 1.3 · shield Speed Boost 1.45 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Elite 2 · 110,000 HP
> **Changes**
> - Boss: max Health +91,000 (19,000→110,000)
> - GenerateShieldAction: amount +22,750 (4750→27,500)
> - PhayzeBehavior: shield Speed Boost +0.05 (1.45→1.5)
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** max Health 110,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 27,500
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.1, 1.15, 1.2, 1.25, 1.3 · shield Speed Boost 1.5 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Elite 3 · 770,000 HP
> **Changes**
> - Boss: max Health +660,000 (110,000→770,000)
> - GenerateShieldAction: amount +165,000 (27,500→192,500)
> - PhayzeBehavior: power Levels 1.2, 1.3, 1.4, 1.5, 1.6
> - PhayzeBehavior: shield Speed Boost +0.05 (1.5→1.55)
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** max Health 770,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 192,500
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.2, 1.3, 1.4, 1.5, 1.6 · shield Speed Boost 1.55 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Elite 4 · 3,100,000 HP
> **Changes**
> - Boss: max Health +2,330,000 (770,000→3,100,000)
> - GenerateShieldAction: amount +582,500 (192,500→775,000)
> - PhayzeBehavior: power Levels 1.3, 1.45, 1.6, 1.75, 1.9
> - PhayzeBehavior: shield Speed Boost +0.05 (1.55→1.6)
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** max Health 3,100,000 · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 775,000
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.3, 1.45, 1.6, 1.75, 1.9 · shield Speed Boost 1.6 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

> [!info]- Elite 5 · 15,500,000 HP
> **Changes**
> - Boss: max Health ∞
> - GenerateShieldAction: amount +3,100,000 (775,000→3,875,000)
> - PhayzeBehavior: power Levels 1.4, 1.6, 1.8, 2, 2.2
> - PhayzeBehavior: shield Speed Boost +0.05 (1.6→1.65)
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** max Health ∞ · layer Number 1 · speed 0.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.8333, 0.6667, 0.5, 0.3333, 0.1667
> > - **RedirectBloonSpawnAction** duration 9999 · rounds 9999
> > - **DashForwardsAction** speed Multiplier 40 · dash Distance 0.08 · dash Animation Name Dash
> > - **GenerateShieldAction** amount 3,875,000
> > - **WaitForSecondsAction** delay Time 2
> > - **PhayzeBehavior** power Levels 1.4, 1.6, 1.8, 2, 2.2 · shield Speed Boost 1.65 · enter Camo Animation Name EnterCamo · enter Camo Immunity Animation Name EnterCamoImmunity · exit Camo Immunity Animation Name ExitCamoImmunity · exit Camo Animation Name ExitCamo
> > - **TimeTrigger** every 24 · trigger Immediately yes
> > - **PhayzeTimerAction #2** restore yes
> > - **WaitForSecondsAction #2** delay Time 12
> > - **SetInvulnerableAction** set yes
> > - **ThrowBloonsAction** add Camo yes · speed Multiplier 1 · offset Min 1 · offset Max 10
> > - **TimeTrigger #2** every 24

%% col-end %%
