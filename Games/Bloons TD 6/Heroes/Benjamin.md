---
tags:
  - btd6/hero
cost: 1200
cost_hard: 1295
xp_scale: 1.5
range: 20
camo: false
role: "Code Monkey"
---

# Benjamin

[[Bloons TD 6]] › [[Heroes]] · **Code Monkey** · game data v57.4

> [!summary] At a glance
> *Using his elite hacking skills, Benjamin can generate extra money for the cause.*
> **Cost** **$1,200** · E $1,020 · H $1,295 · I $1,440 · **XP to level 20** 320,340 (×1.5 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 20 · **Damage** — · **Pierce** — · **Cooldown** —s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 20
- **PerRoundCashBonusTower** cash Per Round 90 · lasts 1s
- **Attack (SharedAttack)** camo ✗
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Hacks in $90 every round. |
| 2 | 270 | Generates $140 per round instead of $90. |
| 3 | 960 | Biohack: 4 closest Monkeys pop an extra layer per attack for 6 seconds. Affected Monkeys can't attack for 2 seconds after effect ends. |
| 4 | 2,460 | Cyber Security - Restores 5 lives at the end of each round. |
| 5 | 5,250 | Bank Hack - all banks earn +5% income. |
| 6 | 10,170 | Skimming - earns +$1 for every new Bloon spawned. |
| 7 | 17,940 | Bloon Trojan - Every few seconds sends a Trojan software virus to random Bloon. Affected Bloon spawns no children when destroyed and produces 1 extra cash for every layer. |
| 8 | 30,420 | Income increased to $250 per round. |
| 9 | 44,490 | Bank hack increased to 12%. |
| 10 | 64,920 | Syphon Funding: Downgrades most newly spawned Bloons by 1 rank. Cash per pop from affected Bloons is double. Lasts 10 seconds. |
| 11 | 89,490 | Income increased to $1000 per round. |
| 12 | 111,090 | Skimming increased to $2 per Bloon. |
| 13 | 136,065 | Biohack increases bonus damage and affects 6 Monkeys for 8 seconds. |
| 14 | 158,475 | Cyber Security adds 10 lives per round and can go up to 100 over starting lives. |
| 15 | 183,045 | Income increased to $2500 per round. |
| 16 | 209,775 | Bloon Trojan is sent more often and earns more cash. |
| 17 | 238,665 | Income increased to $5000 per round. |
| 18 | 269,715 | Bloon Trojan can affect BFB and DDT Bloons. |
| 19 | 294,420 | Biohack lasts 9 seconds and affected Monkeys pop 3 extra layers instead of 2. |
| 20 | 320,340 | Syphon Funding lasts 20 seconds and cash per pop is triple normal for affected Bloons. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Generates $140 per round instead of $90.*

- **PerRoundCashBonusTower**: cash Per Round 90 → cash Per Round 140

### Level 3
*Biohack: 4 closest Monkeys pop an extra layer per attack for 6 seconds. Affected Monkeys can't attack for 2 seconds after effect ends.*

- new **Ability (Biohack)**: cooldown 30s
- new **Ability (Biohack) › Biohack**: lasts 6s · damage Increase 1 · affected Count 4 · filter Towers BananaFarm, MonkeyAcademy, MonkeyVillage, NaturesWardTotem, BananaFarmer, Pontoon, PortableLake, Benjamin, TechBot, EnergisingTotem
- new **Ability (Biohack) › Biohack › DelayedShutoff**: delay 6 · shutoff Time 2

### Level 4
*Cyber Security - Restores 5 lives at the end of each round.*

- new **LifeRegen**: regen Amount 5 · lasts 1.25s

### Level 5
*Bank Hack - all banks earn +5% income.*

- new **BananaCashIncreaseSupport**: is Global yes · multiplier 0.05 · use Tiers yes · first Path Tier -1 · second Path Tier 3 · third Path Tier -1
- new **BananaCashIncreaseSupport › FilterInBaseTowerId**: base Ids BananaFarm

### Level 6
*Skimming - earns +$1 for every new Bloon spawned.*

- new **SkimBloons**: skim Amount 1

### Level 7
*Bloon Trojan - Every few seconds sends a Trojan software virus to random Bloon. Affected Bloon spawns no children when destroyed and produces 1 extra cash for every layer.*

- new **Attack (BloonTrojan)**: camo ✗ · range ∞
- new **Attack (BloonTrojan) › Weapon**: cooldown 5s
- new **Attack (BloonTrojan) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile)**: tag Red
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Blue
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #3**: tag Green
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #4**: tag Yellow
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #5**: tag Bfb
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #6**: tag Ddt
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #7**: tag Zomg
- new **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #8**: tag Bad
- new **Attack (BloonTrojan) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate ∞
- new **Attack (BloonTrojan) › Weapon › Projectile › Travel**: speed 200 · lasts 10s
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Red
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Blue
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**: tag Green
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**: tag Yellow
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #5**: tag Bfb
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #6**: tag Ddt
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #7**: tag Zomg
- new **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #8**: tag Bad
- new **Attack (BloonTrojan) › Weapon › Projectile › IncreaseBloonWorthWithTier**: cash Per Tier 1
- new **Attack (BloonTrojan) › Weapon › Projectile › Applies to bloon**: layers 1 · lasts -1s
- new **Attack (BloonTrojan) › Weapon › RandomRate**: offset Rate 2
- new **Attack (BloonTrojan) › RandomTarget**: can Target Moab yes
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan)**: tag Red
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #2**: tag Blue
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #3**: tag Green
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #4**: tag Yellow
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #5**: tag Zomg
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #6**: tag Ddt
- new **Attack (BloonTrojan) › Filter › FilterMutatedTarget**: mutation Ids StripChildren
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #7**: tag Bad
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #8**: tag Bfb
- new **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #9**: tag Golden · disable When Support Mutator IDs false

### Level 8
*Income increased to $250 per round.*

- **PerRoundCashBonusTower**: cash Per Round 140 → cash Per Round 250
- **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #6**: tag Zomg
- **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #7**: tag Ddt
- **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #6**: tag Zomg
- **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #7**: tag Ddt

### Level 9
*Bank hack increased to 12%.*

- **BananaCashIncreaseSupport**: multiplier 0.05 → multiplier 0.12

### Level 10
*Syphon Funding: Downgrades most newly spawned Bloons by 1 rank. Cash per pop from affected Bloons is double. Lasts 10 seconds.*

- new **Ability (Syphon Funding)**: cooldown 65s
- new **Ability (Syphon Funding) › SyphonFunding**: lasts 10s
- new **Syphon**: multiplier 2 · charges ∞ · lasts -1s · ignore Tags Bad, Ddt, Golden

### Level 11
*Income increased to $1000 per round.*

- **PerRoundCashBonusTower**: cash Per Round 250 → cash Per Round 1000

### Level 12
*Skimming increased to $2 per Bloon.*

- **SkimBloons**: skim Amount 1 → skim Amount 2

### Level 13
*Biohack increases bonus damage and affects 6 Monkeys for 8 seconds.*

- **Ability (Biohack) › Biohack**: lasts 6s → lasts 8s · damage Increase 1 → damage Increase 2 · affected Count 4 → affected Count 6
- **Ability (Biohack) › Biohack › DelayedShutoff**: delay 6 → delay 8

### Level 14
*Cyber Security adds 10 lives per round and can go up to 100 over starting lives.*

- **LifeRegen**: regen Amount 5 → regen Amount 10 · over Regen Amount 100

### Level 15
*Income increased to $2500 per round.*

- **PerRoundCashBonusTower**: cash Per Round 1000 → cash Per Round 2500

### Level 16
*Bloon Trojan is sent more often and earns more cash.*

- **Attack (BloonTrojan) › Weapon**: cooldown 5s → cooldown 3s
- **Attack (BloonTrojan) › Weapon › Projectile › IncreaseBloonWorthWithTier**: cash Per Tier 1 → cash Per Tier 2
- **Attack (BloonTrojan) › Weapon › RandomRate**: offset Rate 2 → offset Rate 1

### Level 17
*Income increased to $5000 per round.*

- **PerRoundCashBonusTower**: cash Per Round 2500 → cash Per Round 5000

### Level 18
*Bloon Trojan can affect BFB and DDT Bloons.*

- **Attack (BloonTrojan)**: camo ✗ → camo ✓
- **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #5**: tag Zomg
- **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #6**: tag Bad
- **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #5**: tag Zomg
- **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #6**: tag Bad
- **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #6**: tag Bad
- **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #7**: tag Golden · disable When Support Mutator IDs false
- **Syphon**: ignore Tags Bad, Ddt, Golden → ignore Tags Bad, Golden
- removed **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #7**
- removed **Attack (BloonTrojan) › Weapon › Projectile › FilterOutTag (Projectile) #8**
- removed **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #7**
- removed **Attack (BloonTrojan) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #8**
- removed **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #8**
- removed **Attack (BloonTrojan) › Filter › FilterOutTag (BloonTrojan) #9**

### Level 19
*Biohack lasts 9 seconds and affected Monkeys pop 3 extra layers instead of 2.*

- **Ability (Biohack) › Biohack**: lasts 8s → lasts 9s · damage Increase 2 → damage Increase 3
- **Ability (Biohack) › Biohack › DelayedShutoff**: delay 8 → delay 9

### Level 20
*Syphon Funding lasts 20 seconds and cash per pop is triple normal for affected Bloons.*

- **Ability (Syphon Funding) › SyphonFunding**: lasts 10s → lasts 20s
- **Syphon**: multiplier 2 → multiplier 3

> [!abstract]- Full stats at level 20
> - **Tower** range 20
> - **PerRoundCashBonusTower** cash Per Round 5000 · lasts 1s
> - **Attack (SharedAttack)** camo ✗
> - **Attack (BloonTrojan)** camo ✓ · range ∞
>   - **Weapon** cooldown 3s
>     - **Projectile** max pierce 1 · pierce 1
>       - **FilterOutTag (Projectile)** tag Red
>       - **FilterOutTag (Projectile) #2** tag Blue
>       - **FilterOutTag (Projectile) #3** tag Green
>       - **FilterOutTag (Projectile) #4** tag Yellow
>       - **FilterOutTag (Projectile) #5** tag Zomg
>       - **FilterOutTag (Projectile) #6** tag Bad
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle ∞ · ignore Seek Angle yes · turn Rate ∞
>       - **Travel** speed 200 · lasts 10s
>         - **FilterOutTag (Projectile)** tag Red
>         - **FilterOutTag (Projectile) #2** tag Blue
>         - **FilterOutTag (Projectile) #3** tag Green
>         - **FilterOutTag (Projectile) #4** tag Yellow
>         - **FilterOutTag (Projectile) #5** tag Zomg
>         - **FilterOutTag (Projectile) #6** tag Bad
>       - **IncreaseBloonWorthWithTier** cash Per Tier 2
>       - **Applies to bloon** layers 1 · lasts -1s
>     - **RandomRate** offset Rate 1
>   - **RandomTarget** can Target Moab yes
>     - **FilterOutTag (BloonTrojan)** tag Red
>     - **FilterOutTag (BloonTrojan) #2** tag Blue
>     - **FilterOutTag (BloonTrojan) #3** tag Green
>     - **FilterOutTag (BloonTrojan) #4** tag Yellow
>     - **FilterOutTag (BloonTrojan) #5** tag Zomg
>     - **FilterMutatedTarget** mutation Ids StripChildren
>     - **FilterOutTag (BloonTrojan) #6** tag Bad
>     - **FilterOutTag (BloonTrojan) #7** tag Golden · disable When Support Mutator IDs false
> - **Ability (Biohack)** cooldown 30s
>   - **Biohack** lasts 9s · damage Increase 3 · affected Count 6 · filter Towers BananaFarm, MonkeyAcademy, MonkeyVillage, NaturesWardTotem, BananaFarmer, Pontoon, PortableLake, Benjamin, TechBot, EnergisingTotem
>     - **DelayedShutoff** delay 9 · shutoff Time 2
> - **Ability (Syphon Funding)** cooldown 65s
>   - **SyphonFunding** lasts 20s
> - **SkimBloons** skim Amount 2
> - **BananaCashIncreaseSupport** is Global yes · multiplier 0.12 · use Tiers yes · first Path Tier -1 · second Path Tier 3 · third Path Tier -1
>   - **FilterInBaseTowerId** base Ids BananaFarm
> - **LifeRegen** regen Amount 10 · over Regen Amount 100 · lasts 1.25s
> - **Syphon** multiplier 3 · charges ∞ · lasts -1s · ignore Tags Bad, Golden
