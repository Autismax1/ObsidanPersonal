---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 20000
health_t5: 3000000
elite_health_t1: 50000
elite_health_t5: 40000000
speed: 1.25
---

# Bloonarius

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Sludge-dwelling Bloonarius spews Bloons as it takes damage.
> When each skull on its health bar is reached, Bloonarius disgorges massive Bloon clusters onto the track.
> Bloonarius' sludge infused husk makes it slow but extremely tough.
> **Tier 1** 20,000 HP · **Tier 5** 3,000,000 HP · **Speed** 1.25 (0.05× red)
%% col-break:22 %%
![[BTD6 Bloonarius.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 20,000 | 1.25 | 50,000 | 1.25 |
| **2** | 75,000 | 1.25 | 300,000 | 1.25 |
| **3** | 350,000 | 1.25 | 2,000,000 | 1.25 |
| **4** | 750,000 | 1.5 | 8,000,000 | 1.5 |
| **5** | 3,000,000 | 1.5 | 40,000,000 | 1.5 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Bloonarius.png|100]]

> [!info]- Tier 1 · 20,000 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** max Health 20,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
> > - **SpawnBloonsAction** bloon Type Ceramic · spawn Count 30 · spawn Over Time 0.02 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Green · spawn Count 30 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Green · spawn Count 8 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 2 · 75,000 HP
> **Changes**
> - Boss: max Health +55,000 (20,000→75,000)
> - SpawnBloonsAction: spawn Count +30 (30→60)
> - SpawnBloonsAction #2: bloon Type Green → Yellow
> - SpawnBloonsAction #2: spawn Count +30 (30→60)
> - SpawnBloonsAction #3: bloon Type Green → Yellow
> - SpawnBloonsAction #3: spawn Count +7 (8→15)
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** max Health 75,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
> > - **SpawnBloonsAction** bloon Type Ceramic · spawn Count 60 · spawn Over Time 0.02 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Yellow · spawn Count 60 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Yellow · spawn Count 15 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 3 · 350,000 HP
> **Changes**
> - Boss: max Health +275,000 (75,000→350,000)
> - SpawnBloonsAction: bloon Type Ceramic → Moab
> - SpawnBloonsAction: spawn Count −54 (60→6)
> - SpawnBloonsAction: spawn Over Time +0.48 (0.02→0.5)
> - SpawnBloonsAction #2: bloon Type Yellow → Pink
> - SpawnBloonsAction #2: spawn Count +40 (60→100)
> - SpawnBloonsAction #3: bloon Type Yellow → Pink
> - SpawnBloonsAction #3: spawn Count +10 (15→25)
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** max Health 350,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
> > - **SpawnBloonsAction** bloon Type Moab · spawn Count 6 · spawn Over Time 0.5 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Pink · spawn Count 100 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Pink · spawn Count 25 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 4 · 750,000 HP
> **Changes**
> - Boss: max Health +400,000 (350,000→750,000)
> - Boss: speed +0.25 (1.25→1.5)
> - SpawnBloonsAction: bloon Type Moab → Zomg
> - SpawnBloonsAction: spawn Count +4 (6→10)
> - SpawnBloonsAction #2: bloon Type Pink → Zebra
> - SpawnBloonsAction #2: spawn Count −40 (100→60)
> - SpawnBloonsAction #3: bloon Type Pink → Zebra
> - SpawnBloonsAction #3: spawn Count −10 (25→15)
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** max Health 750,000 · layer Number 1 · speed 1.5
> > - **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
> > - **SpawnBloonsAction** bloon Type Zomg · spawn Count 10 · spawn Over Time 0.5 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Zebra · spawn Count 60 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Zebra · spawn Count 15 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Tier 5 · 3,000,000 HP
> **Changes**
> - Boss: max Health +2,250,000 (750,000→3,000,000)
> - SpawnBloonsAction: bloon Type Zomg → Bad
> - SpawnBloonsAction: spawn Count −9 (10→1)
> - SpawnBloonsAction: spawn Over Time −0.48 (0.5→0.02)
> - SpawnBloonsAction #2: bloon Type Zebra → Rainbow
> - SpawnBloonsAction #2: spawn Count +40 (60→100)
> - SpawnBloonsAction #3: bloon Type Zebra → Rainbow
> - SpawnBloonsAction #3: spawn Count +10 (15→25)
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** max Health 3,000,000 · layer Number 1 · speed 1.5
> > - **HealthPercentTrigger** percentage Values 0.75, 0.5, 0.25
> > - **SpawnBloonsAction** bloon Type Bad · spawn Count 1 · spawn Over Time 0.02 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Rainbow · spawn Count 100 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Rainbow · spawn Count 25 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Bloonarius Elite.png|100]]

> [!info]- Elite 1 · 50,000 HP
> **Changes**
> - Boss: max Health +30,000 (20,000→50,000)
> - HealthPercentTrigger: percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> - SpawnBloonsAction: spawn Count +40 (30→70)
> - SpawnBloonsAction #2: bloon Type Green → Pink
> - SpawnBloonsAction #2: spawn Count +10 (30→40)
> - SpawnBloonsAction #3: bloon Type Green → Pink
> - SpawnBloonsAction #3: spawn Count +2 (8→10)
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** max Health 50,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Ceramic · spawn Count 70 · spawn Over Time 0.02 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Pink · spawn Count 40 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Pink · spawn Count 10 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 2 · 300,000 HP
> **Changes**
> - Boss: max Health +250,000 (50,000→300,000)
> - SpawnBloonsAction: bloon Type Ceramic → Bfb
> - SpawnBloonsAction: spawn Count −54 (70→16)
> - SpawnBloonsAction: spawn Over Time +0.23 (0.02→0.25)
> - SpawnBloonsAction #2: bloon Type Pink → Rainbow
> - SpawnBloonsAction #3: bloon Type Pink → Rainbow
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** max Health 300,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Bfb · spawn Count 16 · spawn Over Time 0.25 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Rainbow · spawn Count 40 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type Rainbow · spawn Count 10 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 3 · 2,000,000 HP
> **Changes**
> - Boss: max Health +1,700,000 (300,000→2,000,000)
> - SpawnBloonsAction: bloon Type Bfb → Bad
> - SpawnBloonsAction: spawn Count −15 (16→1)
> - ~~spawn Over Time 0.25~~
> - SpawnBloonsAction #2: bloon Type Rainbow → Ceramic
> - SpawnBloonsAction #2: spawn Count +10 (40→50)
> - SpawnBloonsAction #3: bloon Type Rainbow → DdtCamo
> - SpawnBloonsAction #3: spawn Count −1 (10→9)
> - SpawnBloonsAction #3: spawn Over Time +0.44 (0.06→0.5)
> - SpawnBloonsAction #3: spawn Dist Ahead 117
> - ~~spawn Track Min 0.2~~
> - ~~spawn Track Max 0.8~~
> - new SpawnBloonsAction #4: bloon Type Ceramic · spawn Count 13 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** max Health 2,000,000 · layer Number 1 · speed 1.25
> > - **HealthPercentTrigger** percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type Bad · spawn Count 1 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Ceramic · spawn Count 50 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type DdtCamo · spawn Count 9 · spawn Over Time 0.5 · spawn Dist Ahead 117 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #4** bloon Type Ceramic · spawn Count 13 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 4 · 8,000,000 HP
> **Changes**
> - Boss: max Health +6,000,000 (2,000,000→8,000,000)
> - Boss: speed +0.25 (1.25→1.5)
> - SpawnBloonsAction: bloon Type Bad → BadFortified
> - SpawnBloonsAction: spawn Count +1 (1→2)
> - SpawnBloonsAction: spawn Over Time 2.5
> - SpawnBloonsAction #2: bloon Type Ceramic → CeramicRegrowFortified
> - SpawnBloonsAction #2: spawn Count +50 (50→100)
> - SpawnBloonsAction #3: bloon Type DdtCamo → DdtFortifiedCamo
> - SpawnBloonsAction #3: spawn Count +11 (9→20)
> - SpawnBloonsAction #3: spawn Over Time −0.35 (0.5→0.15)
> - SpawnBloonsAction #4: bloon Type Ceramic → Moab
> - SpawnBloonsAction #4: spawn Count −5 (13→8)
> - new SpawnBloonsAction #5: bloon Type Bfb · spawn Count 2 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** max Health 8,000,000 · layer Number 1 · speed 1.5
> > - **HealthPercentTrigger** percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type BadFortified · spawn Count 2 · spawn Over Time 2.5 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type CeramicRegrowFortified · spawn Count 100 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #3** bloon Type DdtFortifiedCamo · spawn Count 20 · spawn Over Time 0.15 · spawn Dist Ahead 117 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #4** bloon Type Moab · spawn Count 8 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #5** bloon Type Bfb · spawn Count 2 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

> [!info]- Elite 5 · 40,000,000 HP
> **Changes**
> - Boss: max Health ∞
> - SpawnBloonsAction: spawn Count +2 (2→4)
> - SpawnBloonsAction: spawn Over Time −2.1 (2.5→0.4)
> - SpawnBloonsAction #2: bloon Type CeramicRegrowFortified → Moab
> - SpawnBloonsAction #2: spawn Count −70 (100→30)
> - SpawnBloonsAction #3: bloon Type DdtFortifiedCamo → DdtCamo
> - SpawnBloonsAction #3: spawn Count −12 (20→8)
> - SpawnBloonsAction #3: spawn Over Time −0.09 (0.15→0.06)
> - SpawnBloonsAction #3: spawn Track Min 0.2
> - SpawnBloonsAction #3: spawn Track Max 0.8
> - ~~spawn Dist Ahead 117~~
> - SpawnBloonsAction #4: bloon Type Moab → ZomgFortified
> - SpawnBloonsAction #4: spawn Count −6 (8→2)
> - loses SpawnBloonsAction #5
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** max Health ∞ · layer Number 1 · speed 1.5
> > - **HealthPercentTrigger** percentage Values 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125
> > - **SpawnBloonsAction** bloon Type BadFortified · spawn Count 4 · spawn Over Time 0.4 · spawn Dist Ahead 45 · invulnerable While Animating yes
> > - **SpawnBloonsAction #2** bloon Type Moab · spawn Count 30 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **HealthPercentTrigger #2** repeat First yes · percentage Values 0.01
> > - **SpawnBloonsAction #3** bloon Type DdtCamo · spawn Count 8 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes
> > - **SpawnBloonsAction #4** bloon Type ZomgFortified · spawn Count 2 · spawn Over Time 0.06 · spawn Track Min 0.2 · spawn Track Max 0.8 · invulnerable While Animating yes

%% col-end %%
