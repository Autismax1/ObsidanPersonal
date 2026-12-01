---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 2512500
elite_health_t1: 41800
elite_health_t5: 33500000
speed: 3.5999999046325684
---

# Vortex

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Vortex moves like lightning and speeds other Bloons along!
> When each health bar skull is reached, Vortex shields itself and sends out a shockwave that stuns nearby Towers before retreating up the track.
> Vortex emits a regular storm pulse, destroying projectiles, including any non-Powers on the track.
> **Tier 1** 20,000 HP · **Tier 5** 2,512,500 HP · **Speed** 3.6 (0.144× red)
%% col-break:22 %%
![[BTD6 Vortex.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 20,000 | 3.6 | 41,800 | 3.75 |
| **2** | 62,800 | 3.6 | 251,000 | 4.05 |
| **3** | 294,000 | 3.9 | 1,675,000 | 4.5 |
| **4** | 628,000 | 4.05 | 6,700,000 | 4.65 |
| **5** | 2,512,500 | 4.2 | 33,500,000 | 4.8 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Vortex.png|100]]

> [!info]- Tier 1 · 20,000 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** max Health 20,000 · layer Number 1 · speed 3.6
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 16 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Tier 2 · 62,800 HP
> **Changes**
> - Boss: max Health +42,800 (20,000→62,800)
> - StunTowersInRadiusAction: stun Duration +3 (16→19)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** max Health 62,800 · layer Number 1 · speed 3.6
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 19 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Tier 3 · 294,000 HP
> **Changes**
> - Boss: max Health +231,200 (62,800→294,000)
> - Boss: speed +0.3 (3.6→3.9)
> - StunTowersInRadiusAction: stun Duration +2 (19→21)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** max Health 294,000 · layer Number 1 · speed 3.9
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 21 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Tier 4 · 628,000 HP
> **Changes**
> - Boss: max Health +334,000 (294,000→628,000)
> - Boss: speed +0.15 (3.9→4.05)
> - StunTowersInRadiusAction: stun Duration +3 (21→24)
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** max Health 628,000 · layer Number 1 · speed 4.05
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 24 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Tier 5 · 2,512,500 HP
> **Changes**
> - Boss: max Health +1,884,500 (628,000→2,512,500)
> - Boss: speed +0.15 (4.05→4.2)
> - StunTowersInRadiusAction: stun Duration +3 (24→27)
> - ReflectProjectilesInRadiusAction: reflection Damper −0.1 (0.6→0.5)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** max Health 2,512,500 · layer Number 1 · speed 4.2
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.75, 0.5, 0.25
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 27 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.5
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Vortex Elite.png|100]]

> [!info]- Elite 1 · 41,800 HP
> **Changes**
> - Boss: max Health +21,800 (20,000→41,800)
> - Boss: speed +0.15 (3.6→3.75)
> - HealthPercentTrigger: percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> - StunTowersInRadiusAction: stun Duration +2 (16→18)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** max Health 41,800 · layer Number 1 · speed 3.75
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 18 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Elite 2 · 251,000 HP
> **Changes**
> - Boss: max Health +209,200 (41,800→251,000)
> - Boss: speed +0.3 (3.75→4.05)
> - StunTowersInRadiusAction: stun Duration +3 (18→21)
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** max Health 251,000 · layer Number 1 · speed 4.05
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 21 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Elite 3 · 1,675,000 HP
> **Changes**
> - Boss: max Health +1,424,000 (251,000→1,675,000)
> - Boss: speed +0.45 (4.05→4.5)
> - StunTowersInRadiusAction: stun Duration +3 (21→24)
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** max Health 1,675,000 · layer Number 1 · speed 4.5
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 24 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Elite 4 · 6,700,000 HP
> **Changes**
> - Boss: max Health +5,025,000 (1,675,000→6,700,000)
> - Boss: speed +0.15 (4.5→4.65)
> - StunTowersInRadiusAction: stun Duration +3 (24→27)
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** max Health 6,700,000 · layer Number 1 · speed 4.65
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 27 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

> [!info]- Elite 5 · 33,500,000 HP
> **Changes**
> - Boss: max Health ∞
> - Boss: speed +0.15 (4.65→4.8)
> - StunTowersInRadiusAction: stun Duration +3 (27→30)
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** max Health ∞ · layer Number 1 · speed 4.8
> > - **HealthPercentTrigger** prevent Fallthrough yes · percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SetInvulnerableAction** set yes
> > - **StunTowersInRadiusAction** stun Duration 30 · paragon Stun Time Multiplier 1 · block Tower Selling yes
> > - **SetSpeedPercentAction** time 0.5 · distance -100
> > - **DestroyProjectilesInRadiusAction** destroyed Item Effect Time 1 · ignore Power Projectiles yes
> > - **ReflectProjectilesInRadiusAction** lasts 6s · inner Radius 60 · outer Radius 80 · reflection Damper 0.6
> > - **BuffBloonSpeed** speed Boost 2.5 · debuff In Radius 40 · speed Boost Overlay Group VortexBloonSpeedBuff
> > - **TimeTrigger** every 5
> > - **WaitForSecondsAction** delay Time 0.5

%% col-end %%
